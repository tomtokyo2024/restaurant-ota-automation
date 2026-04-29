"""
Core abstraction: OTA Data Source.

Unified interface for fetching orders from different OTA channels.
Supports both file-based ingestion and future RPA scraping.
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from src.core.platform_client import OrderData


class OTADataSource(ABC):
    """Abstract interface for OTA order data ingestion."""

    @abstractmethod
    def fetch_pending_orders(self) -> List[OrderData]:
        """Fetch all pending (unconfirmed) orders from this channel."""
        ...

    @abstractmethod
    def get_channel_name(self) -> str:
        """Return the channel identifier (e.g., 'klook', 'kkday')."""
        ...


class FileDataSource(OTADataSource):
    """File-based ingestion: read orders from downloaded CSV/Excel files."""

    def __init__(self, channel: str, file_path: str, field_mapping: dict):
        self.channel = channel
        self.file_path = file_path
        self.field_mapping = field_mapping

    def fetch_pending_orders(self) -> List[OrderData]:
        # TODO: Parse file and map fields to OrderData
        raise NotImplementedError("File parsing not yet implemented")

    def get_channel_name(self) -> str:
        return self.channel


class RPAScraper(OTADataSource):
    """RPA-based ingestion: login and scrape orders from OTA backend."""

    def __init__(self, channel: str, login_url: str, credentials: dict):
        self.channel = channel
        self.login_url = login_url
        self.credentials = credentials

    def fetch_pending_orders(self) -> List[OrderData]:
        # TODO: Implement RPA login + order scraping
        raise NotImplementedError("RPA scraper not yet implemented")

    def get_channel_name(self) -> str:
        return self.channel


def get_ota_source(channel: str, strategy: str = "file", **kwargs) -> OTADataSource:
    """Factory function to create OTA data source."""
    if strategy == "file":
        return FileDataSource(channel=channel, **kwargs)
    elif strategy == "rpa":
        return RPAScraper(channel=channel, **kwargs)
    else:
        raise ValueError(f"Unknown strategy: {strategy}")
