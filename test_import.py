import sys
print("Python version:", sys.version)
print("Python path:", sys.path)
try:
    import pandas
    print("pandas is available")
except ImportError:
    print("pandas is NOT available")