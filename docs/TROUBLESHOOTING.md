# Troubleshooting Guide

## Common Issues

### Azure Authentication Errors

#### Issue: "No valid credentials found"

**Causes:**
- Not logged into Azure CLI
- Expired credentials
- Wrong subscription selected

**Solution:**

```bash
# Login to Azure
az login

# Check current subscription
az account show

# List available subscriptions
az account list --output table

# Set correct subscription
az account set --subscription "subscription-id"
```

#### Issue: "AuthorizationFailed: The client has permission to perform action"

**Cause:** Insufficient IAM permissions

**Solution:**

```bash
# Check current user's role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# Request subscription owner to add required roles
# Required: Virtual Machine Contributor, Reader
```

### VM Connection Issues

#### Issue: Cannot connect to VM (SSH/RDP timeout)

**Causes:**
- Security group rules blocking access
- VM not in "Ready" state
- Network connectivity issues

**Solution:**

```bash
# Check VM status
az vm get-instance-view --name my-vm --resource-group my-rg --query instanceView.statuses

# Verify security group rules
az network nsg rule list --resource-group my-rg --nsg-name my-nsg

# Try opening SSH port
az network nsg rule create --resource-group my-rg \
  --nsg-name my-nsg --name allow-ssh \
  --priority 100 --destination-port-ranges 22 \
  --protocol Tcp --access Allow

# Test connectivity
ssh -v user@vm-ip-address
```

### Monitoring Issues

#### Issue: No metrics appearing

**Causes:**
- Monitoring agent not installed
- Agent not running
- Network connectivity issue

**Solution:**

```bash
# Check agent status
az vm extension list --resource-group my-rg --vm-name my-vm

# Install monitoring agent
az vm extension set --name DependencyAgentLinux \
  --vm-name my-vm --resource-group my-rg \
  --publisher Microsoft.Azure.Monitoring.DependencyAgent

# Restart monitoring agent
# On Linux
sudo systemctl restart waagent

# On Windows
Restart-Service -Name WindowsAzureGuestAgent
```

#### Issue: Metrics collection timeout

**Solution:**

```bash
# Check network connectivity
ping -c 4 8.8.8.8

# Verify Azure endpoints reachable
curl -I https://management.azure.com

# Check firewall rules
sudo iptables -L -n
```

### Performance Issues

#### Issue: High CPU/Memory Usage

**Diagnosis:**

```bash
# Check current metrics
python -m src.monitoring MetricsCollector my-vm

# Check running processes (SSH into VM first)
ps aux --sort=-%cpu
top -n 1 -b

# Check disk I/O
iostat -x 1 5
```

**Solutions:**
- Resize to larger VM: `az vm resize --name my-vm --size Standard_D4s_v3`
- Check for memory leaks in applications
- Review application logs

### Deployment Issues

#### Issue: "ResourceNotFound" errors during operations

**Cause:** Resource doesn't exist or wrong resource group/subscription

**Solution:**

```bash
# List all resources in resource group
az resource list --resource-group my-rg

# Verify resource exists
az vm show --name my-vm --resource-group my-rg

# Check current subscription
az account show --query name
```

### Test Failures

#### Issue: Unit tests pass but integration tests fail

**Cause:** Azure credentials not configured

**Solution:**

```bash
# Set environment variables
export AZURE_SUBSCRIPTION_ID="your-id"
export AZURE_RESOURCE_GROUP="your-rg"

# Run integration tests
make test-integration
```

## Debugging Tips

### Enable Debug Logging

```bash
# Set debug level
export LOG_LEVEL=DEBUG

# Run command with verbose output
python -m src.cli --debug create --name my-vm

# Check debug logs
tail -f logs/debug.log
```

### Azure CLI Debugging

```bash
# Enable Azure CLI debug output
az vm list --debug

# Enable Azure SDK logging
export AZURE_LOG_LEVEL=DEBUG
```

### Network Diagnostics

```bash
# Test DNS resolution
nslookup management.azure.com

# Check network connectivity
nc -zv management.azure.com 443

# Trace route to Azure
traceroute management.azure.com
```

## Performance Optimization

### VM Performance Tuning

```bash
# Check CPU cores
nproc

# Check available memory
free -h

# Check disk performance
fio --filename=/tmp/test --size=1GB --rw=read --bs=4k --numjobs=4
```

### Monitoring Optimization

```bash
# Reduce metrics collection frequency (if needed)
# Edit config file to increase interval
# monitoring:
#   metrics_interval: 300  # Increase from 60
```

## Getting Help

1. Check logs: `logs/` directory
2. Review documentation: `docs/` directory
3. Check existing issues: GitHub Issues
4. Run diagnostics: `make test`
5. Contact support with error messages and logs
