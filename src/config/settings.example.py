"""
Configuration for Restaurant OTA Automation System.

Copy this file to settings.py and fill in your actual values.
NEVER commit settings.py to Git.
"""

import os

# === Environment ===
# "stg" for testing, "prd" for production
ENV = os.getenv("OTA_ENV", "stg")

# === Feishu (Lark) Bitable ===
FEISHU = {
    "app_id": os.getenv("FEISHU_APP_ID", ""),
    "app_secret": os.getenv("FEISHU_APP_SECRET", ""),
    "tables": {
        "stg": {
            "orders": "YOUR_STG_ORDER_TABLE_TOKEN",
            "packages": "YOUR_STG_PACKAGE_TABLE_TOKEN",
            "logs": "YOUR_STG_LOG_TABLE_TOKEN",
        },
        "prd": {
            "orders": "YOUR_PRD_ORDER_TABLE_TOKEN",
            "packages": "YOUR_PRD_PACKAGE_TABLE_TOKEN",
            "logs": "YOUR_PRD_LOG_TABLE_TOKEN",
        },
    },
}

# === Middle Platform ===
PLATFORM = {
    "stg": {
        "base_url": "https://stg.your-platform.com",
        "login_url": "https://stg.your-platform.com/login",
    },
    "prd": {
        "base_url": "https://your-platform.com",
        "login_url": "https://your-platform.com/login",
    },
    "credentials": {
        "username": os.getenv("PLATFORM_USERNAME", ""),
        "password": os.getenv("PLATFORM_PASSWORD", ""),
    },
}

# === OTA Platforms ===
OTA = {
    "klook": {
        "name": "KLOOK",
        # RPA config (future)
        "login_url": "",
        "credentials": {
            "username": os.getenv("KLOOK_USERNAME", ""),
            "password": os.getenv("KLOOK_PASSWORD", ""),
        },
    },
    "kkday": {
        "name": "KKDAY",
        "login_url": "",
        "credentials": {
            "username": os.getenv("KKDAY_USERNAME", ""),
            "password": os.getenv("KKDAY_PASSWORD", ""),
        },
    },
}

# === Scheduler ===
SCHEDULER = {
    "poll_interval_seconds": 300,  # 5 minutes
    "modules": {
        "scraper": {"enabled": True, "interval": 300},
        "mapper": {"enabled": True, "interval": 60},
        "status_poller": {"enabled": True, "interval": 300},
        "ota_shipper": {"enabled": True, "interval": 120},
        "finance_updater": {"enabled": True, "interval": 300},
        "ota_rejecter": {"enabled": True, "interval": 120},
    },
}

# === Notification ===
NOTIFICATION = {
    "email": {
        "smtp_host": os.getenv("SMTP_HOST", ""),
        "smtp_port": int(os.getenv("SMTP_PORT", "587")),
        "sender": os.getenv("SMTP_SENDER", ""),
        "password": os.getenv("SMTP_PASSWORD", ""),
        "recipients": os.getenv("ALERT_RECIPIENTS", "").split(","),
    },
}

# === File Ingestion (Path A - file based) ===
FILE_INGESTION = {
    "watch_dir": os.getenv("WATCH_DIR", "./data/incoming"),
    "processed_dir": os.getenv("PROCESSED_DIR", "./data/processed"),
    "error_dir": os.getenv("ERROR_DIR", "./data/error"),
}

# === Logging ===
LOGGING = {
    "level": os.getenv("LOG_LEVEL", "INFO"),
    "file": os.getenv("LOG_FILE", "./logs/ota_automation.log"),
}
