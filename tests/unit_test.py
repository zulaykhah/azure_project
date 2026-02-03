"""Unit tests for VM Manager."""

import pytest
from src.vm_manager import VMManager, AzureOperationError


class TestVMManager:
    """Test suite for VMManager class."""
    
    def test_initialization(self):
        """Test VMManager initialization."""
        manager = VMManager("test-sub", "test-rg")
        assert manager.subscription_id == "test-sub"
        assert manager.resource_group == "test-rg"
    
    def test_create_vm(self, vm_manager):
        """Test VM creation."""
        result = vm_manager.create_vm("new-vm", "ubuntu")
        assert result["name"] == "new-vm"
        assert result["status"] == "creating"
    
    def test_list_vms(self, vm_manager):
        """Test listing VMs."""
        vms = vm_manager.list_vms()
        assert isinstance(vms, list)
    
    def test_start_vm(self, vm_manager):
        """Test starting a VM."""
        result = vm_manager.start_vm("test-vm")
        assert result is True
    
    def test_stop_vm(self, vm_manager):
        """Test stopping a VM."""
        result = vm_manager.stop_vm("test-vm")
        assert result is True
    
    def test_delete_vm(self, vm_manager):
        """Test deleting a VM."""
        result = vm_manager.delete_vm("test-vm")
        assert result is True
    
    def test_get_vm_status(self, vm_manager):
        """Test getting VM status."""
        status = vm_manager.get_vm_status("test-vm")
        assert status["name"] == "test-vm"
        assert "status" in status
