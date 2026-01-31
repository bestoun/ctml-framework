# Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip package manager

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/ctml-framework.git
cd ctml-framework
```

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python -c "from ctml.core import TestingEngine; print('Installation successful!')"
```

## Dependencies

The framework requires the following packages:

- numpy >= 1.21.0
- pandas >= 1.3.0
- scikit-learn >= 1.0.0
- scipy >= 1.7.0
- matplotlib >= 3.4.0

## Optional Dependencies

For additional features:

```bash
pip install -r requirements-dev.txt  # Development tools
pip install -r requirements-viz.txt  # Visualization tools
```

## Troubleshooting

### Common Issues

**Issue**: ImportError when importing CTML modules

**Solution**: Ensure you're in the correct directory and have activated your virtual environment.

**Issue**: Missing dependencies

**Solution**: Run `pip install -r requirements.txt` again to ensure all dependencies are installed.

## Next Steps

After installation, check out the [User Guide](user_guide.md) to get started with CTML.
