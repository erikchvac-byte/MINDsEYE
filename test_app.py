#!/usr/bin/env python3
"""
Simple test script to verify MINDsEYE core functionality
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))


def test_imports():
    """Test that all modules can be imported"""
    try:
        from PyQt5.QtWidgets import QApplication
        from PyQt5.QtCore import Qt
        from PyQt5.QtGui import QPen, QBrush, QColor, QFont

        print("+ PyQt5 imports successful")
        return True
    except ImportError as e:
        print(f"- Import error: {e}")
        return False


def test_qapplication():
    """Test QApplication creation"""
    try:
        from PyQt5.QtWidgets import QApplication

        app = QApplication([])
        print("+ QApplication created successfully")
        app.quit()
        return True
    except Exception as e:
        print(f"- QApplication error: {e}")
        return False


def main():
    """Run all tests"""
    print("Testing MINDsEYE prerequisites...")

    tests = [
        ("PyQt5 Imports", test_imports),
        ("QApplication", test_qapplication),
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        if test_func():
            passed += 1

    print(f"\nResults: {passed}/{total} tests passed")

    if passed == total:
        print("+ All prerequisites satisfied - application should run")
        return 0
    else:
        print("- Some prerequisites failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
