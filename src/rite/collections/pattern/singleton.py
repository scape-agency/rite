# =============================================================================
# Docstring
# =============================================================================

"""
Singleton Module
================

This module provides a metaclass `SingletonMeta` for implementing the Singleton
design pattern. Classes using this metaclass ensure that only one instance of
the class is created, regardless of how many times it is instantiated.

Classes:
--------
- SingletonMeta: A metaclass for implementing the Singleton pattern.

Features:
---------
- Ensures a single instance of a class.
- Thread-safe by default.
- Provides an easy-to-use interface for creating Singleton classes.

Usage:
------
To use the Singleton pattern, define your class with `SingletonMeta` as its
metaclass:

    class MySingleton(metaclass=SingletonMeta):
        pass  # pylint: disable=unnecessary-pass

Example:
--------
    # Define a Singleton class
    class Configuration(metaclass=SingletonMeta):
        def __init__(self, value):
            self.value = value

    # Test the Singleton behavior
    config1 = Configuration("value1")
    config2 = Configuration("value2")
    assert config1 is config2  # True
    print(config1.value)       # Outputs: value2

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import threading
from typing import Any, ClassVar

# =============================================================================
# Classes
# =============================================================================


class SingletonMeta(type):
    """
    SingletonMeta Class
    ===================

    A metaclass for implementing the Singleton pattern. This ensures that only
    one instance of a class exists throughout the application lifecycle.

    Attributes
    ----------
    _instances : dict[type, Any]
        A dictionary that maps classes to their single instances.

    Methods
    -------
    __call__(*args, **kwargs):
        Overrides the `__call__` method to control instance creation.

    Example
    -------
        # Define a Singleton class
        class Configuration(metaclass=SingletonMeta):
            def __init__(self, value):
                self.value = value
    """

    _instances: ClassVar[dict[type, Any]] = {}
    _lock: ClassVar[threading.RLock] = threading.RLock()

    def __call__(cls, *args, **kwargs) -> Any:
        """
        Ensures that only one instance of the class is created. Updates
        attributes on subsequent calls.

        Parameters:
        -----------
        *args, **kwargs:
            Arguments passed to the class constructor.

        Returns
        -------
        Any:
            The single instance of the class.

        """
        with SingletonMeta._lock:
            if cls not in cls._instances:
                instance = super().__call__(*args, **kwargs)
                cls._instances[cls] = instance
            else:
                instance = cls._instances[cls]
                # Update attributes of the existing instance
                instance.__init__(*args, **kwargs)
        return instance

    @classmethod
    def reset_instance(cls, target_cls: type) -> None:
        """Remove a cached instance for the given class if present."""
        with SingletonMeta._lock:
            cls._instances.pop(target_cls, None)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "SingletonMeta",
]


# =============================================================================
# Example Usage
# =============================================================================
