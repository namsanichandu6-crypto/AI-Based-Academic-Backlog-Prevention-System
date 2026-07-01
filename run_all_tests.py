#!/usr/bin/env python
"""Run all tests for the application"""

import subprocess
import sys

def run_tests():
    """Run all test suites"""
    print("\n" + "="*70)
    print("🧪 RUNNING COMPLETE TEST SUITE")
    print("="*70)
    
    test_suites = [
        ("Database Tests", "tests/test_database.py"),
        ("ML Predictor Tests", "tests/test_predictor.py"),
        ("AI Recommendation Tests", "tests/test_ai.py"),
        ("Integration Tests", "tests/test_integration.py"),
    ]
    
    results = {}
    
    for test_name, test_file in test_suites:
        print(f"\n\n{'='*70}")
        print(f"▶️  {test_name}")
        print(f"{'='*70}\n")
        
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pytest", test_file, "-v", "--tb=short"],
                capture_output=False
            )
            results[test_name] = "✅ PASSED" if result.returncode == 0 else "❌ FAILED"
        except Exception as e:
            results[test_name] = f"❌ ERROR: {str(e)}"
            print(f"\n❌ Error running {test_name}: {str(e)}")
    
    # Print summary
    print(f"\n\n{'='*70}")
    print("📊 TEST SUMMARY")
    print(f"{'='*70}\n")
    
    for test_name, result in results.items():
        print(f"{test_name:.<50} {result}")
    
    passed = sum(1 for r in results.values() if "PASSED" in r)
    total = len(results)
    
    print(f"\n{'Total Tests':.<50} {passed}/{total} PASSED")
    
    if passed == total:
        print(f"\n{'='*70}")
        print("✅ ALL TESTS PASSED!")
        print(f"{'='*70}\n")
        return 0
    else:
        print(f"\n{'='*70}")
        print(f"❌ {total - passed} TEST(S) FAILED")
        print(f"{'='*70}\n")
        return 1

if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)
