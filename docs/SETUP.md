# Setup Guide

## Prerequisites

- Python 3.9+
- Azure CLI 2.50+
- Git
- Pip package manager

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/azure-vm-management.git
cd azure-vm-management
```

### 2. Set Up Python Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies

```bash
make install-dev
```

### 4. Configure Azure Credentials

```bash
# Login to Azure
az login

# Set your subscription
az account set --subscription "your-subscription-id"

# Create .env file
cat > .env << EOF
AZURE_SUBSCRIPTION_ID=your-subscription-id
AZURE_RESOURCE_GROUP=your-resource-group
LOG_LEVEL=INFO
EOF
```

### 5. Run Tests

```bash
# Unit tests only
make test-unit

# All tests
make test
```

## Configuration

### Environment Variables

- `AZURE_SUBSCRIPTION_ID`: Your Azure subscription ID
- `AZURE_RESOURCE_GROUP`: Target resource group
- `LOG_LEVEL`: Logging level (DEBUG/INFO/WARNING/ERROR)

### Configuration Files

Place YAML configs in `config/` directory:

```yaml
# config/default.yml
azure:
  location: eastus
  vm_defaults:
    size: Standard_B2s
    os: ubuntu
monitoring:
  metrics_interval: 60
  retention_days: 30
```

## Development Workflow

### Running Local Development Server

```bash
make run-dev
```

### Code Formatting

```bash
make format
```

### Linting

```bash
make lint
```

### Building Documentation

```bash
make docs
```

## Troubleshooting

### Azure Authentication Issues

```bash
# Verify login
az account show

# Re-authenticate
az login --use-device-code

# Check available subscriptions
az account list
```

### Dependency Issues

```bash
# Clear pip cache
pip cache purge

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Virtual Environment Issues

```bash
# Deactivate current environment
deactivate

# Remove and recreate
rm -rf venv
python -m venv venv
source venv/bin/activate
make install-dev
```
