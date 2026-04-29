# Restaurant OTA Automation System

Automated order processing system connecting OTA sales platforms (KLOOK, KKDAY) with restaurant middle platform via RPA and Feishu integration.

## Overview

This system automates the order lifecycle between OTA sales channels and a restaurant booking middle platform:

```
OTA Platforms → Data Cleaning → Feishu (Unified Order Table) → Middle Platform (RPA) → Status Sync → OTA Platforms
```

### Key Features

- **Multi-channel order aggregation**: Ingest orders from KLOOK, KKDAY (extensible to more platforms)
- **Data cleansing & mapping**: Standardize field formats across different OTA platforms to match middle platform requirements
- **Feishu as central hub**: Collaborative order management for operations team (3 staff)
- **RPA automation**: Browser automation (Playwright) for platforms without API access
- **Strategy Pattern architecture**: Pluggable clients (RPA/API) for future API migration
- **Dual environment support**: STG (testing) and PRD (production) with zero-code switching
- **Human-in-the-loop**: 95% automation with manual fallback for edge cases

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  KLOOK      │     │              │     │   Middle    │
│  KKDAY      │────▶│ Data Mapper  │────▶│  Platform   │
│  (extensible)│    │  + Cleaner   │     │  (RPA/API)  │
└─────────────┘     └──────┬───────┘     └──────┬──────┘
                           │                     │
                    ┌──────▼───────┐      ┌──────▼──────┐
                    │   Feishu     │      │  Status     │
                    │  Bitable     │◀─────│  Poller     │
                    │  ─────────   │      │  ─────────  │
                    │  · Orders    │      │  C+D: Ship  │
                    │  · Packages  │      │  E: Complete│
                    │  · Logs      │      │  F: Reject  │
                    └──────────────┘      └──────┬──────┘
                                                │
                                         ┌──────▼──────┐
                                         │  OTA Write  │
                                         │  Back       │
                                         └─────────────┘
```

## Modules

| Module | Description |
|--------|-------------|
| **A - Order Scraper** | Fetch pending orders from OTA platforms (file-based or RPA) |
| **B - Data Mapper** | Clean & map OTA fields to unified format, write to Feishu |
| **C - Status Poller** | Poll middle platform for status changes, update Feishu |
| **D - OTA Shipper** | On restaurant acceptance, fulfill order on OTA platform |
| **E - Finance Updater** | Mark order as complete in middle platform for settlement |
| **F - OTA Rejecter** | On restaurant rejection, mark order as failed on OTA platform |

## Tech Stack

- **Language**: Python 3.9+
- **Browser Automation**: Playwright
- **Central Database**: Feishu (Lark) Bitable API
- **Deployment**: Docker + Alibaba Cloud ECS (Ubuntu)
- **CI/CD**: GitHub Actions
- **Notification**: Email alerts (login failures, critical errors)

## Project Structure

```
restaurant-ota-automation/
├── .github/workflows/      # CI/CD pipelines
│   ├── lint.yml
│   └── test.yml
├── src/
│   ├── modules/            # 6 RPA modules
│   │   ├── ota_scraper.py
│   │   ├── data_mapper.py
│   │   ├── status_poller.py
│   │   ├── ota_shipper.py
│   │   ├── finance_updater.py
│   │   └── ota_rejecter.py
│   ├── services/           # Shared services
│   │   ├── feishu_client.py
│   │   ├── browser.py
│   │   ├── notifier.py
│   │   └── scheduler.py
│   ├── core/               # Abstract interfaces
│   │   ├── platform_client.py   # Strategy pattern base
│   │   └── ota_source.py        # OTA data source abstraction
│   └── config/
│       ├── settings.py     # (gitignored) actual config
│       └── settings.example.py
├── tests/
├── docs/
├── docker/
│   └── Dockerfile
├── data/
├── .gitignore
├── README.md
└── README_JP.md
```

## Getting Started

> ⚠️ This project is currently in the architecture design phase. Core modules are under development.

### Prerequisites

- Python 3.9+
- Feishu (Lark) account with Bitable API access
- Playwright browser binaries

### Setup

```bash
# Clone
git clone https://github.com/tomtokyo2024/restaurant-ota-automation.git
cd restaurant-ota-automation

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install

# Configure environment
cp src/config/settings.example.py src/config/settings.py
# Edit settings.py with your credentials (never commit this file)
```

## Feishu Tables

| Table | Purpose |
|-------|---------|
| **Orders** | Unified order data from all channels (22 fields) |
| **Package Mapping** | Cross-channel package name mapping (CN/JP) + addresses |
| **Runtime Logs** | Debug info, progress tracking, error records |

## Environment Switching

```python
# src/config/settings.py
ENV = "stg"  # Change to "prd" for production
```

No code changes required — all URLs, table IDs, and credentials are environment-specific.

## Design Decisions

- **Fixed lookup table** for package mapping (accuracy over AI flexibility)
- **File-based ingestion first**, RPA scraping later (reduce platform dependency)
- **Strategy Pattern** for middle platform client (RPA now, API when keys available)
- **95% automation target** with human fallback for verification codes & edge cases

## License

Private project - not for redistribution.
