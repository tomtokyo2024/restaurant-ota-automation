"""
Core abstraction: Platform Client (Strategy Pattern).

Provides a unified interface for interacting with the middle platform.
Currently implemented via RPA; API client reserved for future use.
"""

from abc import ABC, abstractmethod
from typing import Dict, Optional
from dataclasses import dataclass


@dataclass
class OrderData:
    """Unified order data structure."""
    # Base info
    order_id: str           # OTA platform order ID
    channel: str            # Source channel (klook, kkday, etc.)
    package_name: str       # Mapped package name (middle platform format)

    # Customer info
    customer_name: str
    customer_name_kana: str
    customer_email: str
    customer_phone: str
    customer_count: int

    # Booking info
    booking_date: str       # YYYY-MM-DD
    booking_time: str       # HH:MM
    remarks: str            # Special requests / notes

    # Restaurant info
    restaurant_name: str
    restaurant_address: str

    # Financial info
    unit_price: float
    total_price: float
    currency: str

    # Status
    status: str = "pending"  # pending | confirmed | shipped | completed | rejected


class PlatformClient(ABC):
    """Abstract interface for middle platform operations."""

    @abstractmethod
    def login(self) -> bool:
        """Authenticate with the middle platform."""
        ...

    @abstractmethod
    def create_order(self, order: OrderData) -> bool:
        """Submit a new order to the middle platform."""
        ...

    @abstractmethod
    def get_order_status(self, order_id: str) -> Optional[str]:
        """Query current status of an order."""
        ...

    @abstractmethod
    def update_order_status(self, order_id: str, status: str) -> bool:
        """Manually update order status (e.g., mark as completed)."""
        ...

    @abstractmethod
    def close(self) -> None:
        """Clean up resources (browser session, etc.)."""
        ...


class RPAClient(PlatformClient):
    """Current implementation: browser automation via Playwright."""

    def login(self) -> bool:
        # TODO: Implement Playwright login flow
        raise NotImplementedError("RPA login not yet implemented")

    def create_order(self, order: OrderData) -> bool:
        # TODO: Implement RPA order creation
        raise NotImplementedError("RPA order creation not yet implemented")

    def get_order_status(self, order_id: str) -> Optional[str]:
        # TODO: Implement RPA status query
        raise NotImplementedError("RPA status query not yet implemented")

    def update_order_status(self, order_id: str, status: str) -> bool:
        # TODO: Implement RPA status update
        raise NotImplementedError("RPA status update not yet implemented")

    def close(self) -> None:
        # TODO: Close browser session
        pass


class APIClient(PlatformClient):
    """Future implementation: direct API calls (when API keys become available)."""

    def login(self) -> bool:
        # TODO: Implement API authentication
        raise NotImplementedError("API client not yet available")

    def create_order(self, order: OrderData) -> bool:
        raise NotImplementedError("API client not yet available")

    def get_order_status(self, order_id: str) -> Optional[str]:
        raise NotImplementedError("API client not yet available")

    def update_order_status(self, order_id: str, status: str) -> bool:
        raise NotImplementedError("API client not yet available")

    def close(self) -> None:
        pass


def get_platform_client(strategy: str = "rpa", **kwargs) -> PlatformClient:
    """Factory function to create platform client based on strategy."""
    if strategy == "rpa":
        return RPAClient(**kwargs)
    elif strategy == "api":
        return APIClient(**kwargs)
    else:
        raise ValueError(f"Unknown strategy: {strategy}")
