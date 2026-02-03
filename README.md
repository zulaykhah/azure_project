# Azure VM Management Project

A comprehensive solution for managing Azure Virtual Machines with integrated monitoring, automation, and operational capabilities.

## Overview

This project provides tools and scripts for provisioning, configuring, monitoring, and managing Azure Virtual Machines (VMs) at scale. It supports Linux (Ubuntu 24.04) and Windows environments with features including:

- **VM Provisioning**: Automated VM creation and configuration
- **Monitoring**: Real-time performance metrics and diagnostics
- **Automation**: CI/CD workflows for infrastructure deployment
- **Access Control**: IAM policy management
- **Backup & Recovery**: Disaster recovery configurations
- **Networking**: Advanced networking setup and troubleshooting

## Quick Start

### Prerequisites
- Azure CLI 2.50+
- Python 3.9+
- Git
- VS Code (recommended)

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/azure-vm-management.git
cd azure-vm-management

# Install dependencies
pip install -r requirements.txt

# Configure Azure CLI
az login
az account set --subscription "your-subscription-id"
```

### Basic Usage

```bash
# Create a new VM
python src/vm_manager.py create --name my-vm --os ubuntu

# List all VMs
python src/vm_manager.py list

# Start monitoring
python src/monitoring/monitor.py start --vm-name my-vm

# Run diagnostics
python src/diagnostics/diagnose.py --vm-name my-vm
```

## Project Structure

```
azure-vm-management/
├── src/                          # Source code
│   ├── vm_manager.py            # Main VM management module
│   ├── monitoring/              # Monitoring and metrics
│   ├── diagnostics/             # Troubleshooting tools
│   ├── networking/              # Network configuration
│   └── security/                # Security policies
├── tests/                        # Unit and integration tests
├── docs/                         # Documentation
├── config/                       # Configuration files
├── .github/
│   ├── workflows/               # CI/CD pipelines
│   └── copilot-instructions.md # AI agent guidelines
├── requirements.txt             # Python dependencies
├── setup.py                     # Package setup
└── Makefile                     # Build commands
```

## Key Features

### VM Management
- Create, delete, resize VMs
- Manage disks and storage
- Configure networking

### Monitoring & Diagnostics
- CPU, memory, disk utilization tracking
- Network diagnostics
- Agent health monitoring
- Custom metrics support

### Automation
- GitHub Actions CI/CD
- Infrastructure as Code templates
- Scheduled maintenance tasks

### Security
- Role-Based Access Control (RBAC)
- Azure Key Vault integration
- Network security groups

## Documentation

- [Setup Guide](docs/SETUP.md)
- [Configuration Reference](docs/CONFIG.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [API Reference](docs/API.md)

## Development

### Running Tests

```bash
make test
```

### Building Documentation

```bash
make docs
```

### Local Development

```bash
make install-dev
make run-dev
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Run tests: `make test`
4. Submit a pull request

## Troubleshooting

### Common Issues

**VM Connection Failed**
- Check security group rules
- Verify VM is in "Ready" state
- Confirm network connectivity

**Monitoring Agent Offline**
- Verify agent version compatibility
- Check network connectivity
- Review agent logs

See [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) for detailed diagnostics.

## License

MIT License - see LICENSE file for details

## Support

For issues and questions:
- Open an issue on GitHub
- Check existing documentation
- Review troubleshooting guide

## Resources

- [Azure Documentation](https://docs.microsoft.com/azure/)
- [Azure CLI Reference](https://docs.microsoft.com/cli/azure/)
- [VM Best Practices](https://docs.microsoft.com/azure/virtual-machines/windows/tutorial-manage-vm)
