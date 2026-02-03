# API Reference

## VM Manager

### VMManager Class

The main interface for VM operations.

#### `__init__(subscription_id: str, resource_group: str)`

Initialize the VM Manager.

**Parameters:**
- `subscription_id` (str): Azure subscription ID
- `resource_group` (str): Azure resource group name

**Example:**
```python
from src.vm_manager import VMManager

manager = VMManager(
    subscription_id="12345678-...",
    resource_group="my-resource-group"
)
```

#### `create_vm(name: str, os_type: str, size: str = "Standard_B2s") -> Dict`

Create a new virtual machine.

**Parameters:**
- `name` (str): VM name (must be unique in resource group)
- `os_type` (str): Operating system - `"ubuntu"` or `"windows"`
- `size` (str, optional): VM size - default `"Standard_B2s"`

**Returns:**
- Dict with VM creation response including:
  - `name`: VM name
  - `id`: Azure resource ID
  - `status`: Creation status

**Raises:**
- `AzureOperationError`: If VM creation fails

**Example:**
```python
vm = manager.create_vm(
    name="web-server-01",
    os_type="ubuntu",
    size="Standard_D2s_v3"
)
print(f"Created VM: {vm['id']}")
```

#### `list_vms() -> List[Dict]`

List all virtual machines in the resource group.

**Returns:**
- List of VM dictionaries containing:
  - `name`: VM name
  - `status`: Current status (Running/Stopped/etc)
  - `size`: VM size
  - `os`: Operating system
  - `location`: Azure region

**Example:**
```python
vms = manager.list_vms()
for vm in vms:
    print(f"{vm['name']}: {vm['status']}")
```

#### `start_vm(name: str) -> bool`

Start a stopped virtual machine.

**Parameters:**
- `name` (str): VM name

**Returns:**
- bool: True if successful

**Example:**
```python
if manager.start_vm("web-server-01"):
    print("VM started successfully")
```

#### `stop_vm(name: str) -> bool`

Stop a running virtual machine.

**Parameters:**
- `name` (str): VM name

**Returns:**
- bool: True if successful

**Example:**
```python
manager.stop_vm("web-server-01")
```

#### `delete_vm(name: str) -> bool`

Delete a virtual machine.

**Parameters:**
- `name` (str): VM name

**Returns:**
- bool: True if successful

**Example:**
```python
manager.delete_vm("old-vm")
```

#### `get_vm_status(name: str) -> Dict`

Get current status of a virtual machine.

**Parameters:**
- `name` (str): VM name

**Returns:**
- Dict with status information:
  - `name`: VM name
  - `status`: Current state
  - `power_state`: Power state
  - `provisioning_state`: Provisioning state

**Example:**
```python
status = manager.get_vm_status("web-server-01")
print(f"Status: {status['status']}")
```

## Monitoring Module

### MetricsCollector Class

Collects VM performance metrics.

#### `__init__(vm_name: str)`

Initialize metrics collector.

#### `collect_cpu_usage() -> float`

Get CPU usage percentage (0-100).

#### `collect_memory_usage() -> float`

Get memory usage percentage (0-100).

#### `collect_disk_usage() -> float`

Get disk usage percentage (0-100).

#### `collect_network_stats() -> Dict[str, float]`

Get network statistics including:
- `bytes_in`: Bytes received
- `bytes_out`: Bytes sent
- `packets_in`: Packets received
- `packets_out`: Packets sent

#### `get_all_metrics() -> Dict`

Get all metrics with timestamp.

**Example:**
```python
from src.monitoring import MetricsCollector

collector = MetricsCollector("web-server-01")
metrics = collector.get_all_metrics()
print(f"CPU: {metrics['cpu']}%")
print(f"Memory: {metrics['memory']}%")
```

### DiagnosticChecker Class

Runs diagnostic checks on VMs.

#### `__init__(vm_name: str)`

Initialize diagnostic checker.

#### `check_connectivity() -> bool`

Check network connectivity.

#### `check_agent_status() -> bool`

Check Azure monitoring agent status.

#### `check_disk_health() -> bool`

Check disk health status.

#### `run_all_checks() -> Dict[str, bool]`

Run all diagnostic checks.

**Example:**
```python
from src.monitoring import DiagnosticChecker

checker = DiagnosticChecker("web-server-01")
results = checker.run_all_checks()
for check, passed in results.items():
    print(f"{check}: {'✓' if passed else '✗'}")
```

## Configuration Module

### ConfigManager Class

Manage application configuration.

#### `load_env() -> Dict[str, str]`

Load environment variables configuration.

**Returns:**
- Dict with configuration from environment

**Example:**
```python
from src.config import ConfigManager

config = ConfigManager.load_env()
subscription_id = config['subscription_id']
```

#### `load_json(filepath: str) -> Dict`

Load JSON configuration file.

#### `load_yaml(filepath: str) -> Dict`

Load YAML configuration file.

**Example:**
```python
# Load YAML config
config = ConfigManager.load_yaml('config/default.yml')
vm_size = config['vm_defaults']['size']
```

## Exceptions

### AzureOperationError

Base exception for Azure operation failures.

**Example:**
```python
from src.vm_manager import AzureOperationError

try:
    manager.create_vm("test-vm", "ubuntu")
except AzureOperationError as e:
    print(f"Azure operation failed: {e}")
```
