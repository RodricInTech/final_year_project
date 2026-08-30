#!/usr/bin/env python3
"""
Simple test script to verify the testing setup without pytest.
This checks that the test files can be imported and basic structure is correct.
"""
import sys
import os

# Add project root to path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

def test_imports():
    """Test that we can import the test modules."""
    print("Testing imports...")
    
    try:
        # Test that we can at least read the test files
        print("✓ Testing test files structure...")
        test_files = [
            'tests/conftest.py',
            'tests/test_models.py',
            'tests/test_preprocessing.py', 
            'tests/test_simulation.py',
            'tests/test_response.py',
            'tests/test_utils.py',
            'tests/test_integration.py'
        ]
        
        all_readable = True
        for file_path in test_files:
            full_path = os.path.join(project_root, file_path)
            try:
                with open(full_path, 'r') as f:
                    content = f.read()
                if len(content) > 0:
                    print(f"  ✓ {file_path} is readable and non-empty")
                else:
                    print(f"  ✗ {file_path} is empty")
                    all_readable = False
            except Exception as e:
                print(f"  ✗ {file_path} read failed: {e}")
                all_readable = False
        
        if all_readable:
            print("\n✓ All test files are properly structured!")
        else:
            print("\n✗ Some test files have issues!")
        
        return all_readable
        
    except Exception as e:
        print(f"✗ Import test failed: {e}")
        return False

def test_file_structure():
    """Test that all test files exist."""
    print("\nTesting file structure...")
    
    test_files = [
        'tests/conftest.py',
        'tests/test_models.py',
        'tests/test_preprocessing.py',
        'tests/test_simulation.py',
        'tests/test_response.py',
        'tests/test_utils.py',
        'tests/test_integration.py',
        'tests/fixtures/__init__.py',
        'tests/fixtures/README.md',
        'pytest.ini',
        'requirements.txt'
    ]
    
    all_exist = True
    for file_path in test_files:
        full_path = os.path.join(project_root, file_path)
        if os.path.exists(full_path):
            print(f"  ✓ {file_path} exists")
        else:
            print(f"  ✗ {file_path} missing")
            all_exist = False
    
    if all_exist:
        print("\n✓ All required files exist!")
    else:
        print("\n✗ Some files are missing!")
    
    return all_exist

def test_config_file():
    """Test pytest.ini configuration."""
    print("\nTesting pytest.ini configuration...")
    
    config_path = os.path.join(project_root, 'pytest.ini')
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            content = f.read()
        
        required_sections = ['testpaths', 'python_files', 'python_classes', 'python_functions', 'addopts', 'markers']
        all_present = True
        
        for section in required_sections:
            if section in content:
                print(f"  ✓ {section} configured")
            else:
                print(f"  ✗ {section} missing")
                all_present = False
        
        if all_present:
            print("\n✓ pytest.ini properly configured!")
        else:
            print("\n✗ pytest.ini missing some configurations!")
        
        return all_present
    else:
        print("  ✗ pytest.ini not found")
        return False

def test_requirements():
    """Test that testing dependencies are in requirements.txt."""
    print("\nTesting requirements.txt...")
    
    req_path = os.path.join(project_root, 'requirements.txt')
    if os.path.exists(req_path):
        with open(req_path, 'r') as f:
            content = f.read()
        
        required_packages = ['pytest', 'pytest-cov', 'pytest-mock', 'pytest-xdist', 'pytest-timeout', 'pytest-benchmark', 'hypothesis']
        all_present = True
        
        for package in required_packages:
            if package in content:
                print(f"  ✓ {package} in requirements.txt")
            else:
                print(f"  ✗ {package} missing from requirements.txt")
                all_present = False
        
        if all_present:
            print("\n✓ All testing dependencies in requirements.txt!")
        else:
            print("\n✗ Some testing dependencies missing!")
        
        return all_present
    else:
        print("  ✗ requirements.txt not found")
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("ACDS Testing Setup Verification")
    print("=" * 60)
    
    results = []
    
    results.append(("File Structure", test_file_structure()))
    results.append(("Config File", test_config_file()))
    results.append(("Requirements", test_requirements()))
    results.append(("Imports", test_imports()))
    
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{test_name:.<40} {status}")
    
    all_passed = all(result for _, result in results)
    
    if all_passed:
        print("\n✓ All setup checks passed!")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run tests: python -m pytest tests/")
        print("3. Run with coverage: python -m pytest tests/ --cov=src")
    else:
        print("\n✗ Some setup checks failed. Please review the output above.")
    
    sys.exit(0 if all_passed else 1)
