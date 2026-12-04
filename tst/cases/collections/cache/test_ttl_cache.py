# -*- coding: utf-8 -*-


# =============================================================================
# Docstring
# =============================================================================

"""Tests for TTLCache."""

# Import | Standard Library
import time

# Import | Libraries
import pytest

# Import | Local Modules
from src.rite.collections.cache import TTLCache


class TestTTLCache:
    """Test cases for TTLCache class."""

    def test_init(self):
        """Test cache initialization."""
        cache = TTLCache(default_ttl=10.0)
        assert cache.default_ttl == 10.0
        assert cache.max_size is None
        assert len(cache) == 0

    def test_init_with_max_size(self):
        """Test initialization with max size."""
        cache = TTLCache(default_ttl=10.0, max_size=5)
        assert cache.max_size == 5

    def test_init_invalid_ttl(self):
        """Test initialization with invalid TTL."""
        with pytest.raises(ValueError, match="TTL must be positive"):
            TTLCache(default_ttl=0)

        with pytest.raises(ValueError, match="TTL must be positive"):
            TTLCache(default_ttl=-1)

    def test_put_and_get(self):
        """Test basic put and get operations."""
        cache = TTLCache(default_ttl=10.0)
        cache.put("key1", "value1")

        assert cache.get("key1") == "value1"
        assert len(cache) == 1

    def test_get_nonexistent(self):
        """Test getting non-existent key."""
        cache = TTLCache(default_ttl=10.0)
        assert cache.get("missing") is None

    def test_put_with_custom_ttl(self):
        """Test putting with custom TTL."""
        cache = TTLCache(default_ttl=10.0)
        cache.put("key1", "value1", ttl=5.0)

        assert cache.get("key1") == "value1"

    def test_expiration(self):
        """Test that items expire after TTL."""
        cache = TTLCache(default_ttl=0.1)  # 100ms TTL
        cache.put("key1", "value1")

        # Should exist immediately
        assert cache.get("key1") == "value1"

        # Wait for expiration
        time.sleep(0.15)

        # Should be expired
        assert cache.get("key1") is None

    def test_custom_ttl_expiration(self):
        """Test expiration with custom TTL."""
        cache = TTLCache(default_ttl=10.0)
        cache.put("key1", "value1", ttl=0.1)

        assert cache.get("key1") == "value1"

        time.sleep(0.15)
        assert cache.get("key1") is None

    def test_delete(self):
        """Test deleting a key."""
        cache = TTLCache(default_ttl=10.0)
        cache.put("key1", "value1")

        assert cache.delete("key1") is True
        assert cache.get("key1") is None

    def test_delete_nonexistent(self):
        """Test deleting non-existent key."""
        cache = TTLCache(default_ttl=10.0)
        assert cache.delete("missing") is False

    def test_clear(self):
        """Test clearing cache."""
        cache = TTLCache(default_ttl=10.0)
        cache.put("key1", "value1")
        cache.put("key2", "value2")

        cache.clear()
        assert len(cache) == 0

    def test_get_ttl(self):
        """Test getting remaining TTL."""
        cache = TTLCache(default_ttl=10.0)
        cache.put("key1", "value1")

        ttl = cache.get_ttl("key1")
        assert ttl is not None
        assert 9.0 < ttl <= 10.0

    def test_get_ttl_nonexistent(self):
        """Test getting TTL for non-existent key."""
        cache = TTLCache(default_ttl=10.0)
        assert cache.get_ttl("missing") is None

    def test_get_ttl_expired(self):
        """Test getting TTL for expired key."""
        cache = TTLCache(default_ttl=0.1)
        cache.put("key1", "value1")

        time.sleep(0.15)
        assert cache.get_ttl("key1") is None

    def test_max_size_enforcement(self):
        """Test max size enforcement."""
        cache = TTLCache(default_ttl=10.0, max_size=2)
        cache.put("key1", "value1")
        cache.put("key2", "value2")
        cache.put("key3", "value3")  # Should trigger cleanup

        # Should have at most 2 items
        assert len(cache) <= 2

    def test_max_size_with_expiration(self):
        """Test max size with expired items."""
        cache = TTLCache(default_ttl=0.1, max_size=2)
        cache.put("key1", "value1")
        cache.put("key2", "value2")

        # Wait for expiration
        time.sleep(0.15)

        # Add new item, should cleanup expired
        cache.put("key3", "value3")
        assert cache.get("key3") == "value3"
        assert len(cache) == 1  # Only key3 should remain

    def test_contains(self):
        """Test membership checking."""
        cache = TTLCache(default_ttl=10.0)
        cache.put("key1", "value1")

        assert "key1" in cache
        assert "key2" not in cache

    def test_contains_expired(self):
        """Test membership with expired item."""
        cache = TTLCache(default_ttl=0.1)
        cache.put("key1", "value1")

        time.sleep(0.15)
        assert "key1" not in cache

    def test_repr(self):
        """Test string representation."""
        cache = TTLCache(default_ttl=5.0)
        cache.put("key1", "value1")

        repr_str = repr(cache)
        assert "TTLCache" in repr_str
        assert "default_ttl=5.0" in repr_str
        assert "size=1" in repr_str


# =============================================================================
# Fake clock tests
# =============================================================================


@pytest.fixture
def clock(monkeypatch: pytest.MonkeyPatch) -> dict[str, float]:
    """Replace the module's monotonic clock with a settable one."""
    # Import | Standard Library
    import importlib

    module = importlib.import_module("src.rite.collections.cache.ttl_cache")
    now = {"t": 1000.0}

    class FakeTime:
        @staticmethod
        def monotonic() -> float:
            return now["t"]

    monkeypatch.setattr(module, "time", FakeTime)
    return now


class TestTTLCacheClock:
    """TTLCache behaviour under a controlled monotonic clock."""

    def test_reput_at_max_size_does_not_evict_other_key(self, clock):
        """Overwriting a stored key never evicts another key."""
        cache = TTLCache(default_ttl=10.0, max_size=2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("a", 3)
        assert cache.get("a") == 3
        assert cache.get("b") == 2
        assert len(cache) == 2

    def test_eviction_drops_least_recently_written(self, clock):
        """When full, the least recently written live key goes."""
        cache = TTLCache(default_ttl=10.0, max_size=2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("a", 3)  # "b" is now the oldest write
        cache.put("c", 4)
        assert "b" not in cache
        assert cache.get("a") == 3
        assert cache.get("c") == 4

    def test_expired_entries_freed_before_eviction(self, clock):
        """An expired entry makes room instead of a live one."""
        cache = TTLCache(default_ttl=10.0, max_size=2)
        cache.put("short", 1, ttl=1.0)
        cache.put("long", 2)
        clock["t"] += 1.0  # "short" expires exactly now
        cache.put("new", 3)
        assert cache.get("long") == 2
        assert cache.get("new") == 3
        assert cache.get("short") is None

    def test_stored_none_is_a_hit(self, clock):
        """A stored None counts as present; default tells it apart."""
        cache = TTLCache()
        cache.put("k", None)
        assert "k" in cache
        assert cache.get("k", "missing") is None
        assert cache.get("other", "missing") == "missing"

    def test_expiry_and_ttl(self, clock):
        """get_ttl counts down; entries vanish at expiry."""
        cache = TTLCache(default_ttl=5.0)
        cache.put("k", "v")
        assert cache.get_ttl("k") == 5.0
        clock["t"] += 2.0
        assert cache.get_ttl("k") == 3.0
        clock["t"] += 3.0
        assert cache.get_ttl("k") is None
        assert "k" not in cache
        assert len(cache) == 0

    def test_len_excludes_expired(self, clock):
        """len counts only live entries."""
        cache = TTLCache(default_ttl=5.0)
        cache.put("a", 1, ttl=1.0)
        cache.put("b", 2)
        clock["t"] += 1.5
        assert len(cache) == 1

    def test_delete_expired_returns_false(self, clock):
        """Deleting an expired key reports False."""
        cache = TTLCache(default_ttl=1.0)
        cache.put("k", 1)
        clock["t"] += 2.0
        assert cache.delete("k") is False

    def test_non_positive_ttl_removes_key(self, clock):
        """A ttl of zero or less stores nothing and drops the key."""
        cache = TTLCache(default_ttl=5.0)
        cache.put("k", 1)
        cache.put("k", 2, ttl=0)
        assert "k" not in cache
        cache.put("j", 1, ttl=float("nan"))
        assert "j" not in cache

    def test_invalid_arguments(self):
        """NaN TTL and max_size below 1 are rejected."""
        with pytest.raises(ValueError):
            TTLCache(default_ttl=float("nan"))
        with pytest.raises(ValueError):
            TTLCache(max_size=0)

    def test_thread_safety(self):
        """Concurrent writers keep the size bound."""
        # Import | Standard Library
        import threading

        cache = TTLCache(default_ttl=60.0, max_size=50)

        def writer(base: int) -> None:
            for i in range(200):
                cache.put((base, i), i)
                cache.get((base, i - 1))

        threads = [
            threading.Thread(target=writer, args=(n,)) for n in range(8)
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        assert len(cache) == 50
