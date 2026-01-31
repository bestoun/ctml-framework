"""
Unit tests for CTML core module
"""

import pytest
from ctml.core import TestingEngine, TestRegistry, TestResult
from ctml.test_definition import Test


class MockTest(Test):
    """Mock test for testing purposes"""
    
    def __init__(self, name, should_pass=True):
        super().__init__(name)
        self.should_pass = should_pass
    
    def execute(self):
        return self.create_result(
            passed=self.should_pass,
            message="Mock test executed",
            details={"mock": True}
        )


class TestTestingEngine:
    """Test cases for TestingEngine"""
    
    def test_run_single_test(self):
        """Test running a single test"""
        engine = TestingEngine()
        test = MockTest("test1", should_pass=True)
        
        result = engine.run_test(test)
        
        assert result.passed is True
        assert result.test_name == "test1"
        assert result.message == "Mock test executed"
    
    def test_run_multiple_tests(self):
        """Test running multiple tests"""
        engine = TestingEngine()
        tests = [
            MockTest("test1", should_pass=True),
            MockTest("test2", should_pass=True),
            MockTest("test3", should_pass=False)
        ]
        
        results = engine.run_tests(tests)
        
        assert results.total_tests == 3
        assert results.passed_tests == 2
        assert results.failed_tests == 1


class TestTestRegistry:
    """Test cases for TestRegistry"""
    
    def test_register_test(self):
        """Test registering a test"""
        registry = TestRegistry()
        test = MockTest("test1")
        
        registry.register_test(test)
        
        assert len(registry.get_all_tests()) == 1
        assert registry.get_test("test1") is not None
    
    def test_get_test(self):
        """Test retrieving a test by name"""
        registry = TestRegistry()
        test = MockTest("test1")
        registry.register_test(test)
        
        retrieved = registry.get_test("test1")
        
        assert retrieved is not None
        assert retrieved.name == "test1"
    
    def test_remove_test(self):
        """Test removing a test"""
        registry = TestRegistry()
        test = MockTest("test1")
        registry.register_test(test)
        
        registry.remove_test("test1")
        
        assert len(registry.get_all_tests()) == 0


class TestTestResult:
    """Test cases for TestResult"""
    
    def test_create_result(self):
        """Test creating a test result"""
        result = TestResult(
            test_name="test1",
            passed=True,
            message="Test passed",
            details={"key": "value"}
        )
        
        assert result.test_name == "test1"
        assert result.passed is True
        assert result.message == "Test passed"
        assert result.details["key"] == "value"
        assert result.timestamp is not None
