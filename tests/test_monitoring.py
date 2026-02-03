"""Tests for monitoring module."""

import pytest
from src.monitoring import MetricsCollector, DiagnosticChecker


class TestMetricsCollector:
    """Test suite for MetricsCollector."""
    
    def test_initialization(self):
        """Test metrics collector initialization."""
        collector = MetricsCollector("test-vm")
        assert collector.vm_name == "test-vm"
    
    def test_collect_cpu_usage(self):
        """Test CPU usage collection."""
        collector = MetricsCollector("test-vm")
        cpu = collector.collect_cpu_usage()
        assert 0 <= cpu <= 100
    
    def test_collect_memory_usage(self):
        """Test memory usage collection."""
        collector = MetricsCollector("test-vm")
        memory = collector.collect_memory_usage()
        assert 0 <= memory <= 100
    
    def test_collect_disk_usage(self):
        """Test disk usage collection."""
        collector = MetricsCollector("test-vm")
        disk = collector.collect_disk_usage()
        assert 0 <= disk <= 100
    
    def test_collect_network_stats(self):
        """Test network statistics collection."""
        collector = MetricsCollector("test-vm")
        stats = collector.collect_network_stats()
        assert "bytes_in" in stats
        assert "bytes_out" in stats
    
    def test_get_all_metrics(self):
        """Test getting all metrics."""
        collector = MetricsCollector("test-vm")
        metrics = collector.get_all_metrics()
        assert "cpu" in metrics
        assert "memory" in metrics
        assert "disk" in metrics
        assert "network" in metrics
        assert "timestamp" in metrics


class TestDiagnosticChecker:
    """Test suite for DiagnosticChecker."""
    
    def test_initialization(self):
        """Test diagnostic checker initialization."""
        checker = DiagnosticChecker("test-vm")
        assert checker.vm_name == "test-vm"
    
    def test_check_connectivity(self):
        """Test connectivity check."""
        checker = DiagnosticChecker("test-vm")
        result = checker.check_connectivity()
        assert isinstance(result, bool)
    
    def test_check_agent_status(self):
        """Test agent status check."""
        checker = DiagnosticChecker("test-vm")
        result = checker.check_agent_status()
        assert isinstance(result, bool)
    
    def test_check_disk_health(self):
        """Test disk health check."""
        checker = DiagnosticChecker("test-vm")
        result = checker.check_disk_health()
        assert isinstance(result, bool)
    
    def test_run_all_checks(self):
        """Test running all checks."""
        checker = DiagnosticChecker("test-vm")
        results = checker.run_all_checks()
        assert "connectivity" in results
        assert "agent" in results
        assert "disk" in results
        assert all(isinstance(v, bool) for v in results.values())
