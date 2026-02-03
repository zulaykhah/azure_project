"""Configuration management module."""

import os
import json
import yaml
from typing import Dict, Any


class ConfigManager:
    """Manage application configuration."""
    
    @staticmethod
    def load_env() -> Dict[str, str]:
        """Load environment configuration."""
        return {
            "subscription_id": os.getenv("AZURE_SUBSCRIPTION_ID", ""),
            "resource_group": os.getenv("AZURE_RESOURCE_GROUP", ""),
            "log_level": os.getenv("LOG_LEVEL", "INFO"),
        }
    
    @staticmethod
    def load_json(filepath: str) -> Dict[str, Any]:
        """Load JSON configuration file."""
        with open(filepath, 'r') as f:
            return json.load(f)
    
    @staticmethod
    def load_yaml(filepath: str) -> Dict[str, Any]:
        """Load YAML configuration file."""
        with open(filepath, 'r') as f:
            return yaml.safe_load(f)
