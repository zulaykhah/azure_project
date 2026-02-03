"""Test configuration and fixtures."""

import pytest
from unittest.mock import Mock, MagicMock, patch


@pytest.fixture
def mock_azure_client():
    """Provide mock Azure client."""
    return MagicMock()


@pytest.fixture
def vm_manager(mock_azure_client):
    """Provide VM manager with mocked Azure client."""
    from src.vm_manager import VMManager
    
    manager = VMManager("test-subscription", "test-resource-group")
    manager.client = mock_azure_client
    return manager


@pytest.fixture
def sample_vm_data():
    """Provide sample VM data."""
    return {
        "name": "test-vm",
        "os": "Ubuntu 24.04",
        "size": "Standard_B2s",
        "status": "Running",
        "location": "eastus"
    }
