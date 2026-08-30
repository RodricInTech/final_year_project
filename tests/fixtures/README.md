# Test Fixtures Directory

This directory contains test fixtures and sample data for ACDS testing.

## Dynamic Fixtures

Most test fixtures are generated dynamically in `conftest.py` to ensure:
- Reproducibility with fixed random seeds
- Fresh data for each test
- No git conflicts with data files
- Flexible test scenarios

## Available Fixtures

See `../conftest.py` for available fixtures:
- `sample_data` - Basic numpy arrays for ML testing
- `sample_dataframe` - Pandas DataFrame for testing
- `sample_config` - Mock configuration data
- `temp_directory` - Temporary directory for file operations
- `temp_csv_file` - Temporary CSV file with sample data
- `temp_yaml_file` - Temporary YAML configuration file
- `mock_model` - Pre-trained sklearn model for testing
- `sample_attack_data` - Sample attack scenarios
- `sample_alert_data` - Sample security alert data
- `project_root` - Project root directory path
- `data_directory` - Data directory path
- `config_directory` - Config directory path
- `results_directory` - Results directory path

## Adding Static Fixtures

If you need to add static fixture files:
1. Use formats not ignored by .gitignore (e.g., .json, .txt)
2. Or update .gitignore to allow specific fixture files
3. Prefer dynamic fixtures in conftest.py when possible
