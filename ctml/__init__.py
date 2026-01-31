"""
CTML: Continuous Testing for Machine Learning Operations

A comprehensive framework for continuous testing in machine learning operations,
addressing the unique challenges of testing ML systems throughout their lifecycle.
"""

__version__ = "0.1.0"
__author__ = "Your Name"

from ctml.core import TestingEngine, TestRegistry, TestResult, TestSuiteResult
from ctml.test_definition import Test

__all__ = [
    "TestingEngine",
    "TestRegistry",
    "TestResult",
    "TestSuiteResult",
    "Test",
]
