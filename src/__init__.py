"""Azure VM Management - Main CLI entry point."""

import click
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@click.group()
def cli():
    """Azure VM Management CLI."""
    pass


@cli.command()
@click.option('--name', required=True, help='VM name')
@click.option('--os', default='ubuntu', help='Operating system (ubuntu/windows)')
@click.option('--size', default='Standard_B2s', help='VM size')
def create(name, os, size):
    """Create a new virtual machine."""
    click.echo(f"Creating VM '{name}' ({os}, {size})...")
    logger.info(f"VM creation initiated: {name}")


@cli.command()
def list():
    """List all virtual machines."""
    click.echo("Listing virtual machines...")
    logger.info("Fetching VM list")


@cli.command()
@click.option('--name', required=True, help='VM name')
def start(name):
    """Start a virtual machine."""
    click.echo(f"Starting VM '{name}'...")
    logger.info(f"VM start initiated: {name}")


@cli.command()
@click.option('--name', required=True, help='VM name')
def stop(name):
    """Stop a virtual machine."""
    click.echo(f"Stopping VM '{name}'...")
    logger.info(f"VM stop initiated: {name}")


if __name__ == '__main__':
    cli()
