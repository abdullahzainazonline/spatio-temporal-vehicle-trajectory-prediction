"""
Environment Setup & Dependency Verification
Author: Abdullah Zain (AI Engineer)

Installs and verifies required Python packages for the Spatio-Temporal
Vehicle Trajectory Prediction project.
"""
import subprocess
import sys

def install_packages():
    """Install required packages"""
    packages = [
        'pandas', 'numpy', 'matplotlib', 'seaborn', 
        'networkx', 'scikit-learn', 'tensorflow',
        'plotly', 'folium', 'openpyxl', 'xlrd'
    ]
    
    for package in packages:
        try:
            __import__(package)
            print(f"✅ {package} already installed")
        except ImportError:
            print(f"📦 Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def test_imports():
    """Test all required imports"""
    print("\n🧪 Testing imports...")
    
    try:
        import pandas as pd
        import numpy as np
        import matplotlib.pyplot as plt
        import seaborn as sns
        print("✅ Basic data science libraries working")
    except Exception as e:
        print(f"❌ Basic libraries error: {e}")
        return False
    
    try:
        import sklearn
        print("✅ Scikit-learn working")
    except Exception as e:
        print(f"❌ Scikit-learn error: {e}")
    
    try:
        import tensorflow as tf
        print(f"✅ TensorFlow {tf.__version__} working")
    except Exception as e:
        print(f"❌ TensorFlow error: {e}")
    
    try:
        import networkx as nx
        print(f"✅ NetworkX {nx.__version__} working")
    except Exception as e:
        print(f"❌ NetworkX error: {e}")
    
    return True

if __name__ == "__main__":
    print("🚀 Setting up Trajectory Prediction Environment...")
    install_packages()
    if test_imports():
        print("\n✅ Environment setup complete! Ready to run notebook.")
    else:
        print("\n❌ Some issues detected. Please check the errors above.")
