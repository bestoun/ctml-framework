# API Reference

## Core Module

### TestingEngine

Main engine for executing tests.

**Methods:**

- `run_tests(tests: List[Test]) -> TestSuiteResult`: Execute a list of tests and return aggregated results
- `run_test(test: Test) -> TestResult`: Execute a single test

### TestRegistry

Registry for managing test definitions.

**Methods:**

- `register_test(test: Test) -> None`: Register a test in the registry
- `get_test(name: str) -> Test`: Retrieve a test by name
- `get_all_tests() -> List[Test]`: Get all registered tests
- `remove_test(name: str) -> None`: Remove a test from the registry

### TestResult

Represents the result of a single test execution.

**Attributes:**

- `test_name: str`: Name of the executed test
- `passed: bool`: Whether the test passed
- `message: str`: Result message
- `details: Dict`: Additional result details
- `timestamp: datetime`: Execution timestamp

### TestSuiteResult

Aggregated results from multiple test executions.

**Attributes:**

- `test_results: List[TestResult]`: Individual test results
- `total_tests: int`: Total number of tests executed
- `passed_tests: int`: Number of tests that passed
- `failed_tests: int`: Number of tests that failed

**Methods:**

- `summary() -> str`: Generate a summary report
- `to_dict() -> Dict`: Convert results to dictionary format

## Test Definition Module

### Test

Base class for all tests.

**Methods:**

- `execute() -> TestResult`: Execute the test (must be implemented by subclasses)
- `create_result(passed: bool, message: str, details: Dict = None) -> TestResult`: Create a test result

## Data Quality Module

### DataQualityTest

Test for data quality validation.

**Constructor:**

```python
DataQualityTest(name: str, target: DataFrame, checks: List[str])
```

**Parameters:**

- `name`: Test name
- `target`: DataFrame to validate
- `checks`: List of checks to perform (e.g., "completeness", "range", "distribution")

### DataProfiler

Profiler for analyzing data characteristics.

**Methods:**

- `profile(data: DataFrame) -> Dict`: Generate a comprehensive data profile

## Drift Detection Module

### DataDriftDetector

Detector for data and concept drift.

**Constructor:**

```python
DataDriftDetector(reference_data: DataFrame, current_data: DataFrame, threshold: float = 0.05)
```

**Methods:**

- `detect_drift() -> Dict`: Detect drift in the current data compared to reference
- `calculate_drift_score(feature: str) -> float`: Calculate drift score for a specific feature

## Model Quality Module

### ModelEvaluationTest

Test for model performance evaluation.

**Constructor:**

```python
ModelEvaluationTest(name: str, target: Model, test_data: Array, test_labels: Array, metrics: List[str])
```

**Methods:**

- `evaluate() -> Dict`: Evaluate model performance on test data

### RobustnessTest

Test for model robustness under perturbations.

**Constructor:**

```python
RobustnessTest(name: str, model: Model, test_data: Array, perturbation_type: str)
```

## Pipeline Validation Module

### PipelineTest

Test for ML pipeline validation.

**Constructor:**

```python
PipelineTest(name: str, target: Pipeline, performance_threshold: float)
```

**Methods:**

- `validate_pipeline() -> Dict`: Validate pipeline integrity and performance

## Integration Module

### CICDIntegration

Integration with CI/CD systems.

**Methods:**

- `export_results(results: TestSuiteResult, format: str) -> str`: Export results in specified format
- `trigger_pipeline(config: Dict) -> bool`: Trigger CI/CD pipeline

### MLOpsIntegration

Integration with MLOps platforms.

**Methods:**

- `log_results(results: TestSuiteResult, platform: str) -> None`: Log results to MLOps platform
- `create_alert(condition: str, message: str) -> None`: Create alert based on test results

## Utilities Module

### CTMLEncoder

Custom JSON encoder for CTML objects.

### convert_bools_to_ints

Utility function to convert boolean values to integers for JSON serialization.

**Signature:**

```python
convert_bools_to_ints(obj: Any) -> Any
```
