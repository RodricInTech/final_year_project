# Contributing Guide

Thank you for your interest in contributing to the Adaptive Cyber Defense System (ACDS)! This document provides guidelines and instructions for contributing to the project.

## Table of Contents

- [Getting Started](#getting-started)
- [Contribution Guidelines](#contribution-guidelines)
- [Development Workflow](#development-workflow)
- [Coding Standards](#coding-standards)
- [Testing Requirements](#testing-requirements)
- [Documentation Standards](#documentation-standards)
- [Pull Request Process](#pull-request-process)
- [Community Guidelines](#community-guidelines)

## Getting Started

### Prerequisites

Before contributing, ensure you have:

- Python 3.10.12 or higher installed
- Git installed and configured
- A GitHub account (for pull requests)
- Familiarity with machine learning concepts
- Understanding of cybersecurity basics

### Initial Setup

1. **Fork the Repository**
   ```bash
   # Navigate to the repository on GitHub
   # Click the "Fork" button in the top right corner
   ```

2. **Clone Your Fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/final_year_project.git
   cd final_year_project
   ```

3. **Set Up Development Environment**
   ```bash
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   # Install dependencies
   pip install -r requirements.txt
   pip install pytest pytest-cov black flake8
   ```

4. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/your-bug-fix
   ```

## Contribution Guidelines

### Types of Contributions

We welcome the following types of contributions:

#### 🐛 Bug Fixes
- Fix reported issues
- Resolve edge cases
- Improve error handling

#### ✨ New Features
- Add new detection models
- Implement new attack types
- Enhance preprocessing capabilities
- Add visualization options

#### 📚 Documentation
- Improve existing documentation
- Add examples and tutorials
- Fix documentation errors
- Translate documentation

#### 🧪 Testing
- Add test coverage
- Improve existing tests
- Add performance benchmarks
- Create integration tests

#### 🎨 Code Quality
- Refactor code for clarity
- Improve performance
- Add type hints
- Enhance code organization

### What to Work On

Check the following areas for contribution opportunities:

1. **Issues**: Look for open issues labeled "good first issue" or "help wanted"
2. **Documentation**: Areas marked with "TODO" or incomplete sections
3. **Tests**: Modules with low test coverage
4. **Features**: Feature requests in the issue tracker

### Before You Start

1. **Check Existing Issues**: Search for similar issues or pull requests
2. **Discuss Major Changes**: For significant changes, open an issue first
3. **Understand the Codebase**: Read the [Architecture](ARCHITECTURE.md) documentation
4. **Review Code Style**: Follow the coding standards outlined below

## Development Workflow

### 1. Plan Your Contribution

- **Small Changes**: Directly implement and test
- **Medium Changes**: Create an issue to discuss approach
- **Large Changes**: Propose in an issue and get feedback before implementation

### 2. Implementation

```bash
# Make your changes
# Ensure code follows style guidelines
# Add tests for new functionality
# Update documentation as needed
```

### 3. Local Testing

```bash
# Run tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_models.py

# Check code style
flake8 src/

# Format code
black src/

# Run full test suite with coverage
python -m pytest tests/ --cov=src --cov-report=html
```

### 4. Commit Changes

```bash
# Stage changes
git add .

# Commit with descriptive message
git commit -m "Add new detection model for DDoS attacks

- Implemented LSTM-based DDoS detection
- Added unit tests for new model
- Updated documentation with usage examples
- Achieved 95% test coverage for new module"

# Push to your fork
git push origin feature/your-feature-name
```

### 5. Create Pull Request

1. Navigate to your fork on GitHub
2. Click "New Pull Request"
3. Provide a clear description of your changes
4. Link to related issues
5. Wait for review and feedback

## Coding Standards

### Python Code Style

Follow PEP 8 guidelines with these project-specific conventions:

#### Formatting

Use Black for consistent formatting:
```bash
black src/ tests/
```

#### Line Length
- Maximum line length: 100 characters
- Use line breaks for longer lines

#### Imports
- Group imports: standard library, third-party, local
- Use absolute imports for project modules
- Order imports alphabetically within groups

```python
# Standard library
import os
import sys
from pathlib import Path

# Third-party
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Local
from src.preprocessing.data_preprocessor import DataPreprocessor
from src.models.detection_models import DetectionModels
```

#### Naming Conventions

- **Classes**: `PascalCase` (e.g., `DataPreprocessor`)
- **Functions/Methods**: `snake_case` (e.g., `handle_missing_values`)
- **Variables**: `snake_case` (e.g., `detection_rate`)
- **Constants**: `UPPER_SNAKE_CASE` (e.g., `MAX_FEATURES`)
- **Private Methods**: `_leading_underscore` (e.g., `_internal_method`)

#### Docstrings

Use Google-style docstrings:

```python
def preprocess_data(self, data_path: str, feature_selection: bool = True) -> dict:
    """
    Preprocess raw network traffic data for machine learning.
    
    Args:
        data_path: Path to the raw data file.
        feature_selection: Whether to perform feature selection.
        
    Returns:
        Dictionary containing processed features and labels.
        
    Raises:
        FileNotFoundError: If data file does not exist.
        ValueError: If data format is invalid.
        
    Example:
        >>> preprocessor = DataPreprocessor()
        >>> data = preprocessor.preprocess_data("data/raw/traffic.csv")
        >>> print(data['X_train'].shape)
        (1000, 20)
    """
```

#### Type Hints

Use type hints for function signatures:

```python
from typing import Dict, List, Optional, Tuple
import pandas as pd
import numpy as np

def train_model(
    X_train: np.ndarray,
    y_train: np.ndarray,
    model_type: str = "random_forest"
) -> Dict[str, float]:
    """Train a detection model and return performance metrics."""
    pass

def select_features(
    data: pd.DataFrame,
    n_features: int,
    method: str = "mutual_info"
) -> Tuple[pd.DataFrame, List[str]]:
    """Select top features from dataset."""
    pass
```

### Code Organization

#### File Structure

- One class per file (typically)
- Related functions in same module
- Utility functions in separate files
- Configuration in dedicated files

#### Class Structure

```python
class ExampleClass:
    """Example class demonstrating structure."""
    
    def __init__(self, param1: str, param2: int):
        """Initialize the class."""
        self.param1 = param1
        self.param2 = param2
        self._internal_state = None
    
    @property
    def computed_property(self) -> float:
        """Compute and return a property."""
        return self.param2 * 0.5
    
    def public_method(self) -> bool:
        """Public method with docstring."""
        self._internal_method()
        return True
    
    def _internal_method(self) -> None:
        """Internal method with underscore prefix."""
        self._internal_state = "initialized"
```

### Error Handling

#### Exception Handling

```python
def load_data(file_path: str) -> pd.DataFrame:
    """
    Load data from file with proper error handling.
    
    Args:
        file_path: Path to the data file.
        
    Returns:
        DataFrame containing the loaded data.
        
    Raises:
        FileNotFoundError: If file does not exist.
        ValueError: If file format is invalid.
    """
    if not Path(file_path).exists():
        raise FileNotFoundError(f"Data file not found: {file_path}")
    
    try:
        data = pd.read_csv(file_path)
    except Exception as e:
        raise ValueError(f"Failed to load data: {e}")
    
    return data
```

#### Logging

Use logging instead of print statements:

```python
import logging

logger = logging.getLogger(__name__)

def process_data(data: pd.DataFrame) -> pd.DataFrame:
    """Process data with logging."""
    logger.info(f"Processing {len(data)} records")
    
    try:
        result = data.dropna()
        logger.info(f"Removed {len(data) - len(result)} records with missing values")
        return result
    except Exception as e:
        logger.error(f"Error processing data: {e}")
        raise
```

### Performance Considerations

#### Vectorization

Use NumPy/Pandas vectorized operations:

```python
# Good: Vectorized
def calculate_features(df: pd.DataFrame) -> pd.DataFrame:
    df['new_feature'] = df['feature1'] * df['feature2']
    return df

# Avoid: Loop-based
def calculate_features_slow(df: pd.DataFrame) -> pd.DataFrame:
    for i in range(len(df)):
        df.loc[i, 'new_feature'] = df.loc[i, 'feature1'] * df.loc[i, 'feature2']
    return df
```

#### Memory Efficiency

```python
# Use efficient data types
df['category'] = df['category'].astype('category')
df['small_int'] = df['small_int'].astype('int8')

# Process in chunks for large datasets
chunk_size = 10000
for chunk in pd.read_csv('large_file.csv', chunksize=chunk_size):
    process_chunk(chunk)
```

## Testing Requirements

### Test Coverage

- **Minimum Coverage**: 80% for new code
- **Critical Components**: 90%+ coverage
- **Bug Fixes**: Add tests for the specific bug

### Test Types

#### Unit Tests

Test individual functions and classes:

```python
def test_feature_selection():
    """Test feature selection function."""
    data = create_sample_data()
    selected_features = select_features(data, n_features=5)
    
    assert len(selected_features) == 5
    assert all(isinstance(f, str) for f in selected_features)
```

#### Integration Tests

Test component interactions:

```python
def test_preprocessing_to_model_pipeline():
    """Test complete preprocessing to model pipeline."""
    preprocessor = DataPreprocessor()
    detector = DetectionModels()
    
    data = preprocessor.preprocess(train_path, test_path)
    detector.train_all_models(
        data['X_train'].values,
        data['y_train'].values,
        data['X_test'].values,
        data['y_test'].values
    )
    
    assert detector.best_model_name is not None
```

#### Edge Case Tests

Test boundary conditions and error cases:

```python
def test_empty_dataset_handling():
    """Test handling of empty datasets."""
    with pytest.raises(ValueError):
        process_data(pd.DataFrame())

def test_single_sample_dataset():
    """Test handling of single sample datasets."""
    data = pd.DataFrame({'feature': [1], 'label': [0]})
    result = process_data(data)
    assert len(result) == 1
```

### Test Organization

```python
# tests/test_module_name.py
import pytest
import numpy as np
from src.module import ClassToTest

class TestClassToTest:
    """Test suite for ClassToTest."""
    
    @pytest.fixture
    def sample_data(self):
        """Fixture providing sample data."""
        return np.random.rand(100, 10)
    
    def test_basic_functionality(self, sample_data):
        """Test basic functionality."""
        obj = ClassToTest()
        result = obj.process(sample_data)
        assert result is not None
    
    @pytest.mark.slow
    def test_slow_operation(self):
        """Test slow operation (marked as slow)."""
        pass
```

## Documentation Standards

### Code Documentation

#### Module Documentation

```python
"""
Data Preprocessing Module

This module provides functionality for preprocessing network traffic data
for intrusion detection systems. It includes data cleaning, feature selection,
normalization, and encoding capabilities.

Classes:
    DataPreprocessor: Main preprocessing pipeline coordinator
    
Functions:
    handle_missing_values: Handle missing data in datasets
    remove_duplicates: Remove duplicate records
    select_features: Select most relevant features
"""
```

#### Function Documentation

Include:
- Purpose of the function
- Parameters with types and descriptions
- Return value with type and description
- Raised exceptions
- Usage examples

### README Updates

When adding features:
1. Update the main README with new capabilities
2. Add usage examples
3. Update installation instructions if needed
4. Add relevant links to detailed documentation

### Documentation Files

When adding new modules:
1. Update ARCHITECTURE.md with new components
2. Add configuration parameters to CONFIGURATION.md
3. Update USAGE.md with new usage patterns
4. Add testing information to TESTING.md

### Inline Comments

Use comments to explain:
- Complex algorithms
- Non-obvious logic
- Workarounds for known issues
- Future improvements

```python
# Use EWMA for smooth threshold adaptation
# This prevents rapid threshold changes that could cause instability
threshold = alpha * current_metric + (1 - alpha) * previous_threshold

# TODO: Implement more sophisticated feature selection
# Current method is basic correlation-based
selected_features = correlation_selection(data, n_features)
```

## Pull Request Process

### Pull Request Guidelines

#### PR Title

Use descriptive titles:
- ✅ "Add LSTM-based DDoS detection model"
- ✅ "Fix memory leak in preprocessing module"
- ❌ "Update code"
- ❌ "Fix bug"

#### PR Description

Include:
- **Summary**: Brief description of changes
- **Motivation**: Why this change is needed
- **Changes**: Detailed list of modifications
- **Testing**: How you tested the changes
- **Screenshots**: For UI/visual changes
- **Related Issues**: Link to related issues

#### PR Template

```markdown
## Summary
Brief description of changes

## Motivation
Why this change is needed

## Changes
- Added new feature X
- Fixed bug Y
- Updated documentation Z

## Testing
- Added unit tests for new functionality
- All existing tests pass
- Test coverage: 85%

## Checklist
- [ ] Code follows project style guidelines
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] All tests pass
- [ ] No merge conflicts

## Related Issues
Closes #123
Related to #456
```

### Review Process

#### Before Submitting

1. **Self-Review**
   - Code follows style guidelines
   - Tests pass locally
   - Documentation is updated
   - No unnecessary files included

2. **Checklist**
   - [ ] Code compiles without errors
   - [ ] All tests pass
   - [ ] New tests added for new features
   - [ ] Documentation updated
   - [ ] Commit messages are clear

#### During Review

- Be responsive to feedback
- Address review comments promptly
- Update PR based on suggestions
- Keep PR history clean (squash commits if needed)

#### After Approval

- Wait for maintainer to merge
- Monitor for any post-merge issues
- Be prepared to fix bugs that emerge

### Merge Policies

- **Squash Merge**: For small PRs with multiple commits
- **Merge Commit**: For significant features
- **Rebase**: Only when specifically requested

## Community Guidelines

### Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on what is best for the community
- Show empathy towards other community members

### Communication

- Use clear, professional language
- Ask questions when unsure
- Share knowledge and help others
- Celebrate contributions and achievements

### Issue Reporting

When reporting issues:

1. **Search First**: Check if issue already exists
2. **Use Template**: Follow issue template
3. **Provide Details**: Include steps to reproduce, environment info
4. **Be Specific**: Clear descriptions help us help you

#### Issue Template

```markdown
## Description
Clear description of the issue

## Steps to Reproduce
1. Step one
2. Step two
3. Step three

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Environment
- Python version: 3.10.12
- OS: Ubuntu 22.04
- Package versions: from requirements.txt

## Additional Context
Any other relevant information
```

### Feature Requests

When requesting features:

1. **Explain Use Case**: Why is this feature needed?
2. **Propose Solution**: How should it work?
3. **Consider Alternatives**: Have you considered other approaches?
4. **Willing to Contribute**: Are you willing to implement it?

## Recognition

### Contributors

All contributors are recognized in:
- CONTRIBUTORS.md file
- Release notes
- Project documentation

### Attribution

- Code contributions maintain authorship
- Significant features credited in documentation
- Research papers cite contributors appropriately

## Getting Help

### Resources

- **Documentation**: Check docs/ directory
- **Issues**: Search existing issues
- **Discussions**: Use GitHub Discussions for questions
- **Email**: Contact maintainers for sensitive issues

### Asking Questions

When asking for help:

1. **Be Specific**: Clear questions get better answers
2. **Provide Context**: Share relevant code and environment
3. **Show Research**: Explain what you've already tried
4. **Be Patient**: Community members volunteer their time

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.

## Additional Resources

- [Python Style Guide](https://peps8.org/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [Testing Best Practices](https://docs.pytest.org/)
- [Effective Git Commits](https://chris.beams.io/posts/git-commit/)
- [Project Architecture](ARCHITECTURE.md)
- [Testing Guide](TESTING.md)

---

Thank you for contributing to the Adaptive Cyber Defense System! Your contributions help make cybersecurity more accessible and effective for everyone.