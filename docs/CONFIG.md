# Configuration Reference

## Environment Variables

### Required

| Variable | Description | Example |
|----------|-------------|---------|
| `AZURE_SUBSCRIPTION_ID` | Azure subscription ID | `12345678-1234-1234-1234-123456789012` |
| `AZURE_RESOURCE_GROUP` | Azure resource group name | `my-resource-group` |

### Optional

| Variable | Default | Description |
|----------|---------|-------------|
| `LOG_LEVEL` | `INFO` | Logging level (DEBUG/INFO/WARNING/ERROR) |
| `AZURE_LOCATION` | `eastus` | Default Azure region |
| `METRICS_INTERVAL` | `60` | Metrics collection interval (seconds) |

## YAML Configuration

```yaml
# Global settings
global:
  environment: production
  log_level: INFO

# Azure settings
azure:
  location: eastus
  availability_zone: 1
  
# VM defaults
vm_defaults:
  size: Standard_B2s
  os_type: ubuntu
  osdisk_size_gb: 30
  data_disk_size_gb: 100
  auto_shutdown: false

# Monitoring
monitoring:
  enabled: true
  metrics_interval: 60
  retention_days: 30
  alerts:
    cpu_threshold: 80
    memory_threshold: 90
    disk_threshold: 85

# Networking
networking:
  vnet_name: my-vnet
  subnet_name: my-subnet
  nsg_name: my-nsg

# Security
security:
  enable_rbac: true
  key_vault_name: my-keyvault
  require_mfa: false
```

## CLI Commands

### VM Management

```bash
# List all VMs
azure-vm list

# Create VM
azure-vm create --name my-vm --os ubuntu --size Standard_B2s

# Start VM
azure-vm start --name my-vm

# Stop VM
azure-vm stop --name my-vm

# Delete VM
azure-vm delete --name my-vm

# Get VM status
azure-vm status --name my-vm
```

### Monitoring

```bash
# Get metrics
azure-vm metrics --name my-vm

# Run diagnostics
azure-vm diagnose --name my-vm

# View logs
azure-vm logs --name my-vm --lines 100
```

## Azure SKUs

### Common VM Sizes

| SKU | vCPU | RAM (GB) | Disk (GB) | Use Case |
|-----|------|----------|-----------|----------|
| Standard_B1s | 1 | 1 | 30 | Testing |
| Standard_B2s | 2 | 4 | 30 | Development |
| Standard_B2ms | 2 | 8 | 30 | Web Apps |
| Standard_D2s_v3 | 2 | 8 | 30 | General Purpose |
| Standard_D4s_v3 | 4 | 16 | 30 | Production |

## Networking Configuration

### Security Groups

```bash
# Create NSG
az network nsg create --name my-nsg \
  --resource-group my-rg

# Add inbound rule
az network nsg rule create --name allow-ssh \
  --nsg-name my-nsg \
  --priority 100 \
  --source-address-prefixes '*' \
  --source-port-ranges '*' \
  --destination-address-prefixes '*' \
  --destination-port-ranges 22 \
  --access Allow \
  --protocol Tcp
```

## Backup Configuration

```yaml
backup:
  enabled: true
  schedule: daily
  time: "02:00"
  retention_days: 7
  vault_name: my-backup-vault
```
