# CTML User Guide

## Introduction

This guide covers the essential concepts and usage patterns for the CTML framework.

## Core Concepts

### Testing Engine

The Testing Engine is the central component that orchestrates test execution:

```python
from ctml.core import TestingEngine

engine = TestingEngine()
results = engine.run_tests(test_list)
```

### Test Registry

The Test Registry manages test definitions and configurations:

```python
from ctml.core import TestRegistry

registry = TestRegistry()
registry.register_test(my_test)
all_tests = registry.get_all_tests()
```

### Test Definitions

Tests are defined using the base Test class:

```python
from ctml.test_definition import Test

class MyCustomTest(Test):
    def execute(self):
        # Test logic here
        return self.create_result(passed=True, message="Test passed")
```

## Testing Dimensions

### Data Quality Testing

Validate data completeness, consistency, and statistical properties:

```python
from ctml.data_quality import DataQualityTest, DataProfiler

# Create a data quality test
test = DataQualityTest(
    name="completeness_check",
    target=dataframe,
    checks=["completeness", "range", "distribution"]
)

# Profile your data
profiler = DataProfiler()
profile = profiler.profile(dataframe)
```

### Drift Detection

Monitor and detect data and concept drift:

```python
from ctml.drift_detection import DataDriftDetector

detector = DataDriftDetector(
    reference_data=training_data,
    current_data=production_data,
    threshold=0.05
)

drift_results = detector.detect_drift()
```

### Model Quality Assessment

Evaluate model performance and robustness:

```python
from ctml.model_quality import ModelEvaluationTest

test = ModelEvaluationTest(
    name="accuracy_test",
    target=model,
    test_data=X_test,
    test_labels=y_test,
    metrics=["accuracy", "precision", "recall"]
)
```

### Pipeline Validation

Test ML pipeline integrity and performance:

```python
from ctml.pipeline_validation import PipelineTest

test = PipelineTest(
    name="pipeline_performance",
    target=pipeline,
    performance_threshold=1.0  # seconds
)
```

## Integration with CI/CD

### GitHub Actions Example

```yaml
name: ML Testing

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.8
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run CTML tests
        run: python run_tests.py
```

### Jenkins Pipeline Example

```groovy
pipeline {
    agent any
    stages {
        stage('Test') {
            steps {
                sh 'pip install -r requirements.txt'
                sh 'python run_tests.py'
            }
        }
    }
}
```

## Best Practices

1. **Define Clear Test Objectives**: Each test should have a specific purpose
2. **Set Appropriate Thresholds**: Balance sensitivity with false positives
3. **Monitor Continuously**: Run tests regularly in production
4. **Document Test Results**: Keep records for analysis and debugging
5. **Integrate Early**: Add testing to your development workflow from the start

## Advanced Usage

### Custom Test Definitions

Create specialized tests for your use case:

```python
from ctml.test_definition import Test

class CustomBusinessLogicTest(Test):
    def __init__(self, name, model, business_rules):
        super().__init__(name)
        self.model = model
        self.business_rules = business_rules
    
    def execute(self):
        violations = []
        for rule in self.business_rules:
            if not rule.validate(self.model):
                violations.append(rule.name)
        
        passed = len(violations) == 0
        message = f"Found {len(violations)} violations" if not passed else "All rules satisfied"
        
        return self.create_result(passed=passed, message=message, details={"violations": violations})
```

### Batch Testing

Run multiple tests efficiently:

```python
from ctml.core import TestingEngine, TestRegistry

registry = TestRegistry()
registry.register_test(test1)
registry.register_test(test2)
registry.register_test(test3)

engine = TestingEngine()
results = engine.run_tests(registry.get_all_tests())

# Analyze results
for result in results.test_results:
    print(f"{result.test_name}: {'PASSED' if result.passed else 'FAILED'}")
```

## Troubleshooting

### Test Failures

If tests are failing unexpectedly:

1. Check test thresholds - they may be too strict
2. Verify input data quality
3. Review test logs for detailed error messages
4. Ensure model and data are compatible

### Performance Issues

If tests are running slowly:

1. Use sampling for large datasets
2. Parallelize independent tests
3. Cache expensive computations
4. Profile test execution to identify bottlenecks

## Next Steps

- Explore the [API Reference](api_reference.md) for detailed documentation
- Check out [Examples](../examples/) for practical use cases
- Join the community discussions on GitHub
