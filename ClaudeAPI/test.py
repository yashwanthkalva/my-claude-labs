"""
Test file for the calculate_pi function in main.py
"""
import math
from main import calculate_pi


def test_calculate_pi_default():
    """Test calculate_pi with default parameter (5 digits)"""
    result = calculate_pi()
    expected = 3.14159  # Pi to 5 decimal places
    
    print(f"Test 1 - Default (5 digits):")
    print(f"  Result:   {result}")
    print(f"  Expected: {expected}")
    print(f"  Match: {result == expected}")
    
    assert result == expected, f"Expected {expected}, but got {result}"
    print("  ✓ PASSED\n")


def test_calculate_pi_accuracy():
    """Test that calculated pi is close to math.pi"""
    result = calculate_pi(5)
    
    print(f"Test 2 - Accuracy check:")
    print(f"  Calculated: {result}")
    print(f"  math.pi:    {math.pi}")
    print(f"  Rounded:    {round(math.pi, 5)}")
    
    # Check that it matches math.pi rounded to 5 decimal places
    assert abs(result - math.pi) < 0.000001, f"Pi calculation not accurate enough"
    print("  ✓ PASSED\n")


def test_calculate_pi_different_digits():
    """Test calculate_pi with different digit parameters"""
    test_cases = [
        (1, 3.1),
        (2, 3.14),
        (3, 3.142),
        (4, 3.1416),
        (5, 3.14159),
    ]
    
    print(f"Test 3 - Different digit parameters:")
    for digits, expected in test_cases:
        result = calculate_pi(digits)
        print(f"  {digits} digits - Result: {result}, Expected: {expected}, Match: {result == expected}")
        assert result == expected, f"For {digits} digits: expected {expected}, but got {result}"
    
    print("  ✓ PASSED\n")


def test_pi_value_range():
    """Test that pi is in the correct range"""
    result = calculate_pi(5)
    
    print(f"Test 4 - Value range check:")
    print(f"  Result: {result}")
    print(f"  In range [3.14, 3.15]: {3.14 <= result <= 3.15}")
    
    assert 3.14 <= result <= 3.15, f"Pi value {result} is out of expected range"
    print("  ✓ PASSED\n")


if __name__ == "__main__":
    print("=" * 60)
    print("Running tests for calculate_pi function")
    print("=" * 60 + "\n")
    
    try:
        test_calculate_pi_default()
        test_calculate_pi_accuracy()
        test_calculate_pi_different_digits()
        test_pi_value_range()
        
        print("=" * 60)
        print("ALL TESTS PASSED! ✓")
        print("=" * 60)
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
