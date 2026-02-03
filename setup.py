"""Setup configuration for Azure VM Management project."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="azure-vm-management",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Azure Virtual Machine management and monitoring solution",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/azure-vm-management",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 3 - Alpha",
        "Intended Audience :: System Administrators",
    ],
    python_requires=">=3.9",
    install_requires=[
        "azure-identity>=1.14.0",
        "azure-mgmt-compute>=30.0.0",
        "azure-mgmt-network>=23.0.0",
        "azure-mgmt-monitor>=6.0.0",
        "azure-mgmt-resource>=23.0.0",
        "click>=8.1.0",
        "pyyaml>=6.0",
        "python-dotenv>=1.0.0",
        "requests>=2.31.0",
    ],
    entry_points={
        "console_scripts": [
            "azure-vm=src.cli:main",
        ],
    },
)
