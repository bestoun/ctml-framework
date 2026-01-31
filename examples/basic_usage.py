"""
Basic Usage Example for CTML Framework

This example demonstrates the fundamental usage patterns of the CTML framework
for continuous testing in machine learning operations.
"""

import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

from ctml.core import TestingEngine, TestRegistry
from ctml.data_quality import DataQualityTest, DataProfiler
from ctml.drift_detection import DataDriftDetector
from ctml.model_quality import ModelEvaluationTest


def main():
    print("CTML Framework - Basic Usage Example")
    print("=" * 50)
    
    # Generate sample data
    X, y = make_classification(
        n_samples=1000,
        n_features=10,
        n_informative=8,
        n_redundant=2,
        random_state=42
    )
    
    # Convert to DataFrame
    feature_names = [f"feature_{i}" for i in range(X.shape[1])]
    df = pd.DataFrame(X, columns=feature_names)
    df['target'] = y
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train a simple model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    print("\n1. Data Quality Testing")
    print("-" * 50)
    
    # Create data quality test
    data_quality_test = DataQualityTest(
        name="data_completeness_check",
        target=df,
        checks=["completeness", "range"]
    )
    
    # Create test registry
    registry = TestRegistry()
    registry.register_test(data_quality_test)
    
    # Create testing engine
    engine = TestingEngine()
    
    # Run data quality tests
    results = engine.run_tests([data_quality_test])
    print(f"Data Quality Test: {'PASSED' if results.test_results[0].passed else 'FAILED'}")
    print(f"Message: {results.test_results[0].message}")
    
    print("\n2. Data Profiling")
    print("-" * 50)
    
    # Profile the data
    profiler = DataProfiler()
    profile = profiler.profile(df)
    
    print(f"Dataset shape: {profile['shape']}")
    print(f"Missing values: {profile['missing_values']}")
    print(f"Data types: {profile['dtypes']}")
    
    print("\n3. Drift Detection")
    print("-" * 50)
    
    # Create reference and current datasets
    reference_df = pd.DataFrame(X_train, columns=feature_names)
    current_df = pd.DataFrame(X_test, columns=feature_names)
    
    # Detect drift
    drift_detector = DataDriftDetector(
        reference_data=reference_df,
        current_data=current_df,
        threshold=0.05
    )
    
    drift_results = drift_detector.detect_drift()
    print(f"Drift detected: {drift_results['drift_detected']}")
    print(f"Drifted features: {drift_results['drifted_features']}")
    
    print("\n4. Model Evaluation")
    print("-" * 50)
    
    # Create model evaluation test
    model_test = ModelEvaluationTest(
        name="model_accuracy_test",
        target=model,
        test_data=X_test,
        test_labels=y_test,
        metrics=["accuracy", "precision", "recall"]
    )
    
    # Run model test
    model_results = engine.run_tests([model_test])
    print(f"Model Test: {'PASSED' if model_results.test_results[0].passed else 'FAILED'}")
    print(f"Message: {model_results.test_results[0].message}")
    
    print("\n5. Complete Test Suite")
    print("-" * 50)
    
    # Register all tests
    registry.register_test(model_test)
    
    # Run all tests
    all_results = engine.run_tests(registry.get_all_tests())
    
    print(f"\nTotal Tests: {all_results.total_tests}")
    print(f"Passed: {all_results.passed_tests}")
    print(f"Failed: {all_results.failed_tests}")
    
    print("\n" + "=" * 50)
    print("Example completed successfully!")


if __name__ == "__main__":
    main()
