# -*- coding: utf-8 -*-


# =============================================================================
# Docstring
# =============================================================================

"""Tests for LRUCache."""

# Import | Libraries
import pytest

# Import | Local Modules
from src.rite.collections.cache import LRUCache


class TestLRUCache:
    """Test cases for LRUCache class."""

    def test_init(self):
        """Test cache initialization."""
        cache = LRUCache(5)
        assert cache.capacity == 5
        assert len(cache) == 0

    def test_init_invalid_capacity(self):
        """Test initialization with invalid capacity."""
        with pytest.raises(ValueError, match="Capacity must be at least 1"):
            LRUCache(0)

    def test_put_and_get(self):
        """Test basic put and get operations."""
        cache = LRUCache(3)
        cache.put("key1", "value1")

        assert cache.get("key1") == "value1"
        assert len(cache) == 1

    def test_get_nonexistent(self):
        """Test getting non-existent key."""
        cache = LRUCache(3)
        assert cache.get("missing") is None

    def test_put_updates_existing(self):
        """Test updating existing key."""
        cache = LRUCache(3)
        cache.put("key1", "value1")
        cache.put("key1", "value2")

        assert cache.get("key1") == "value2"
        assert len(cache) == 1

    def test_lru_eviction(self):
        """Test LRU eviction policy."""
        cache = LRUCache(3)
        cache.put("key1", "value1")
        cache.put("key2", "value2")
        cache.put("key3", "value3")
        cache.put("key4", "value4")  # Should evict key1

        assert cache.get("key1") is None
        assert cache.get("key2") == "value2"
        assert cache.get("key3") == "value3"
        assert cache.get("key4") == "value4"

    def test_get_updates_recency(self):
        """Test that get updates recency."""
        cache = LRUCache(3)
        cache.put("key1", "value1")
        cache.put("key2", "value2")
        cache.put("key3", "value3")

        # Access key1 to make it recently used
        cache.get("key1")

        # Add key4, should evict key2 (least recently used)
        cache.put("key4", "value4")

        assert cache.get("key1") == "value1"
        assert cache.get("key2") is None
        assert cache.get("key3") == "value3"
        assert cache.get("key4") == "value4"

    def test_delete(self):
        """Test deleting a key."""
        cache = LRUCache(3)
        cache.put("key1", "value1")

        assert cache.delete("key1") is True
        assert cache.get("key1") is None
        assert len(cache) == 0

    def test_delete_nonexistent(self):
        """Test deleting non-existent key."""
        cache = LRUCache(3)
        assert cache.delete("missing") is False

    def test_clear(self):
        """Test clearing cache."""
        cache = LRUCache(3)
        cache.put("key1", "value1")
        cache.put("key2", "value2")

        cache.clear()
        assert len(cache) == 0
        assert cache.get("key1") is None

    def test_keys(self):
        """Test getting all keys."""
        cache = LRUCache(5)
        cache.put("key1", "value1")
        cache.put("key2", "value2")
        cache.put("key3", "value3")

        keys = cache.keys()
        assert set(keys) == {"key1", "key2", "key3"}

    def test_values(self):
        """Test getting all values."""
        cache = LRUCache(5)
        cache.put("key1", "value1")
        cache.put("key2", "value2")

        values = cache.values()
        assert set(values) == {"value1", "value2"}

    def test_items(self):
        """Test getting all items."""
        cache = LRUCache(5)
        cache.put("key1", "value1")
        cache.put("key2", "value2")

        items = cache.items()
        assert set(items) == {("key1", "value1"), ("key2", "value2")}

    def test_contains(self):
        """Test membership checking."""
        cache = LRUCache(3)
        cache.put("key1", "value1")

        assert "key1" in cache
        assert "key2" not in cache

    def test_repr(self):
        """Test string representation."""
        cache = LRUCache(10)
        cache.put("key1", "value1")

        repr_str = repr(cache)
        assert "LRUCache" in repr_str
        assert "capacity=10" in repr_str
        assert "size=1" in repr_str


# =============================================================================
# Default, TTL, stats and thread-safety tests
# =============================================================================


@pytest.fixture
def clock(monkeypatch: pytest.MonkeyPatch) -> dict[str, float]:
    """Replace the module's monotonic clock with a settable one."""
    # Import | Standard Library
    import importlib

    module = importlib.import_module("src.rite.collections.cache.lru_cache")
    now = {"t": 50.0}

    class FakeTime:
        @staticmethod
        def monotonic() -> float:
            return now["t"]

    monkeypatch.setattr(module, "time", FakeTime)
    return now


class TestLRUCacheExtras:
    """LRUCache defaults, TTL, counters and locking."""

    def test_get_default_and_stored_none(self):
        """default tells a miss from a stored None."""
        cache = LRUCache(2)
        cache.put("n", None)
        assert cache.get("n", "miss") is None
        assert cache.get("x", "miss") == "miss"
        assert "n" in cache
        assert (cache.hits, cache.misses) == (1, 1)

    def test_eviction_counter(self):
        """Evictions are counted."""
        cache = LRUCache(1)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("b", 3)
        assert cache.evictions == 1
        assert cache.items() == [("b", 3)]

    def test_ttl_instance_and_per_put(self, clock):
        """Instance and per-entry TTLs expire entries."""
        cache = LRUCache(5, ttl=10.0)
        cache.put("a", 1)
        cache.put("b", 2, ttl=1.0)
        clock["t"] += 1.0
        assert cache.get("b") is None
        assert cache.keys() == ["a"]
        assert cache.values() == [1]
        assert len(cache) == 1
        clock["t"] += 9.0
        assert "a" not in cache
        assert cache.delete("a") is False

    def test_per_put_ttl_without_default(self, clock):
        """A per-entry TTL works on a cache without a default TTL."""
        cache = LRUCache(5)
        cache.put("a", 1, ttl=2.0)
        cache.put("b", 2)
        clock["t"] += 3.0
        assert cache.keys() == ["b"]

    def test_non_positive_ttl_removes(self):
        """ttl <= 0 removes the key instead of storing it."""
        cache = LRUCache(5)
        cache.put("a", 1)
        cache.put("a", 2, ttl=0)
        assert "a" not in cache

    def test_invalid_ttl(self):
        """A non-positive or NaN default TTL is rejected."""
        for bad in (0, -1, float("nan")):
            with pytest.raises(ValueError):
                LRUCache(2, ttl=bad)

    def test_get_or_set(self):
        """The factory runs only on a miss."""
        cache = LRUCache(2)
        calls: list[int] = []

        def factory() -> int:
            calls.append(1)
            return 42

        assert cache.get_or_set("k", factory) == 42
        assert cache.get_or_set("k", factory) == 42
        assert calls == [1]

    def test_thread_safety(self):
        """Concurrent writers keep the capacity bound."""
        # Import | Standard Library
        import threading

        cache = LRUCache(64)

        def writer(base: int) -> None:
            for i in range(300):
                cache.put((base, i), i)
                cache.get((base, i // 2))

        threads = [
            threading.Thread(target=writer, args=(n,)) for n in range(8)
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        assert len(cache) == 64
