"""
Linear Equations - Practice Exercises

Complete the functions below to practice linear equation concepts.
Run this file to check your solutions.
"""

import numpy as np


def exercise_1():
    """
    Exercise 1: Simple Linear Equation
    Solve for x: 5x - 7 = 18
    
    Expected result: 5.0
    """
    # TODO: Calculate x
    # Step 1: Add 7 to both sides: 5x = 25
    # Step 2: Divide by 5: x = 5
    
    x = None  # Replace None with your answer
    return 5


def exercise_2():
    """
    Exercise 2: Real-life Example - Phone Plan 📱
    A phone plan charges $30 per month plus $0.10 per text message.
    If your bill is $45, how many text messages did you send?
    
    Equation: y = 0.10x + 30, where y = 45
    
    Expected result: 150
    """
    # TODO: Calculate number of messages
    # Given: 45 = 0.10x + 30
    # Solve for x
    
    x = 150  # Replace None with your answer
    return x


def exercise_3():
    """
    Exercise 3: Slope Calculation
    Calculate the slope between points (2, 3) and (5, 12).
    
    Formula: m = (y₂ - y₁)/(x₂ - x₁)
    
    Expected result: 3.0
    """
    # TODO: Calculate slope
    x1, y1 = 2, 3
    x2, y2 = 5, 12
    
    m = (y2 - y1) / (x2 - x1)
    return m


def exercise_4():
    """
    Exercise 4: Perpendicular Lines
    If a line L₁ has a slope of -1/3, what is the slope of a line L₂
    that is perpendicular to L₁?
    
    Hint: Perpendicular slopes are negative reciprocals
    
    Expected result: 3.0
    """
    # TODO: Calculate perpendicular slope
    slope_L1 = -1/3
    
    slope_L2 =  -1 / slope_L1
    return slope_L2


def exercise_5():
    """
    Exercise 5: System of Equations - Movie Theater 🎫
    Solve the system using NumPy:
        3x + 2y = 44
        2x + 3y = 41
    
    Where x = adult ticket price, y = child ticket price
    
    Expected result: (10.0, 7.0)
    """
    # TODO: Solve the system using numpy
    A = np.array([[3, 2],
                  [2, 3]], dtype=float)
    B = np.array([[44],
                  [41]], dtype=float)
    
    # Solve: X = np.linalg.solve(A, B)
    X = np.linalg.solve(A, B)
    
    if X is not None:
        x = X[0, 0]
        y = X[1, 0]
        return (x, y)
    return None


def exercise_6():
    """
    Exercise 6: Slope-Intercept Form
    Convert the equation 4x + 2y = 10 to slope-intercept form (y = mx + b).
    Return the slope.
    
    Steps:
    1. Solve for y: 2y = -4x + 10
    2. Divide by 2: y = -2x + 5
    3. Slope is -2
    
    Expected result: -2.0
    """
    slope_calculated = -4/2
    slope = -2.0
    y_intercept = 5.0        
    
    return slope


def exercise_7():
    """
    Exercise 7: Verify Linear Equation Solution
    Verify that x = 5, y = 3 is a solution to the system:
        x + y = 8
        2x - y = 7
    
    Return True if it's a solution, False otherwise.
    """
    x, y = 5, 3
    
    # TODO: Check if (5, 3) satisfies both equations
    eq1_satisfied = 5+3  == 8
    eq2_satisfied = 2*5 - 3 == 7  # 2x - y == 7
    
    if eq1_satisfied is not None and eq2_satisfied is not None:
        return eq1_satisfied and eq2_satisfied
    return eq1_satisfied and eq2_satisfied


def exercise_8():
    """
    Exercise 8: Parallel Lines
    Given line L₁: y = 2x + 3
    Create a parallel line L₂ that passes through point (0, -1)
    
    Parallel lines have the same slope.
    Return the y-intercept of L₂.
    
    Expected result: -1.0
    """
    
    slope = 2
    y_intercept =  -1     
    return y_intercept


def exercise_9():
    """
    Exercise 9: Intersection Point
    Find the intersection point of two lines:
        Line 1: y = x + 1
        Line 2: y = -x + 5
    
    Expected result: (2.0, 3.0)
    """
    # TODO: Find intersection point
    # Set equations equal: x + 1 = -x + 5
    # Solve for x, then find y
    
    x =  4/2
    y = x + 1
    
    if x is not None and y is not None:
        return (x, y)
    return None


def exercise_10():
    """
    Exercise 10: Distance from Origin
    Calculate the distance from the origin (0, 0) to point (3, 4)
    using the distance formula: d = sqrt((x₂-x₁)² + (y₂-y₁)²)
    
    Expected result: 5.0
    """
    # TODO: Calculate distance
    x1, y1 = 0, 0
    x2, y2 = 3, 4
    
    distance =  np.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return distance


# ============================================================================
# Test your solutions
# ============================================================================

def test_solutions():
    """Run tests to check your solutions"""
    
    print("=" * 80)
    print("Testing Your Solutions")
    print("=" * 80)
    
    passed = 0
    total = 10
    
    # Test Exercise 1
    print("\n" + "=" * 80)
    print("Exercise 1: Simple Linear Equation")
    print("=" * 80)
    print("Solve for x: 5x - 7 = 18")
    result1 = exercise_1()
    expected1 = 5.0
    if result1 is not None and abs(result1 - expected1) < 0.01:
        print(f"✓ Correct! x = {result1}")
        passed += 1
    else:
        print(f"✗ Incorrect. Expected: {expected1}, Got: {result1}")
        print("Hint: Add 7 to both sides, then divide by 5")
    
    # Test Exercise 2
    print("\n" + "=" * 80)
    print("Exercise 2: Phone Plan Problem")
    print("=" * 80)
    print("Plan: $30/month + $0.10 per text")
    print("Bill: $45")
    result2 = exercise_2()
    expected2 = 150
    if result2 is not None and abs(result2 - expected2) < 0.01:
        print(f"✓ Correct! {int(result2)} text messages")
        passed += 1
    else:
        print(f"✗ Incorrect. Expected: {expected2}, Got: {result2}")
        print("Hint: Solve 45 = 0.10x + 30 for x")
    
    # Test Exercise 3
    print("\n" + "=" * 80)
    print("Exercise 3: Slope Calculation")
    print("=" * 80)
    print("Points: (2, 3) and (5, 12)")
    result3 = exercise_3()
    expected3 = 3.0
    if result3 is not None and abs(result3 - expected3) < 0.01:
        print(f"✓ Correct! Slope = {result3}")
        passed += 1
    else:
        print(f"✗ Incorrect. Expected: {expected3}, Got: {result3}")
        print("Hint: m = (y₂ - y₁)/(x₂ - x₁) = (12-3)/(5-2)")
    
    # Test Exercise 4
    print("\n" + "=" * 80)
    print("Exercise 4: Perpendicular Lines")
    print("=" * 80)
    print("Original slope: -1/3")
    result4 = exercise_4()
    expected4 = 3.0
    if result4 is not None and abs(result4 - expected4) < 0.01:
        print(f"✓ Correct! Perpendicular slope = {result4}")
        passed += 1
    else:
        print(f"✗ Incorrect. Expected: {expected4}, Got: {result4}")
        print("Hint: Flip the fraction and change the sign")
    
    # Test Exercise 5
    print("\n" + "=" * 80)
    print("Exercise 5: Movie Theater System")
    print("=" * 80)
    print("3x + 2y = 44")
    print("2x + 3y = 41")
    result5 = exercise_5()
    expected5 = (10.0, 7.0)
    if result5 is not None:
        if abs(result5[0] - expected5[0]) < 0.01 and abs(result5[1] - expected5[1]) < 0.01:
            print(f"✓ Correct! Adult: ${result5[0]:.0f}, Child: ${result5[1]:.0f}")
            passed += 1
        else:
            print(f"✗ Incorrect. Expected: {expected5}, Got: {result5}")
    else:
        print(f"✗ Incorrect. Expected: {expected5}, Got: None")
        print("Hint: Use np.linalg.solve(A, B)")
    
    # Test Exercise 6
    print("\n" + "=" * 80)
    print("Exercise 6: Slope-Intercept Form")
    print("=" * 80)
    print("Convert: 4x + 2y = 10")
    result6 = exercise_6()
    expected6 = -2.0
    if result6 is not None and abs(result6 - expected6) < 0.01:
        print(f"✓ Correct! Slope = {result6}")
        passed += 1
    else:
        print(f"✗ Incorrect. Expected: {expected6}, Got: {result6}")
        print("Hint: Solve for y: 2y = -4x + 10, then y = -2x + 5")
    
    # Test Exercise 7
    print("\n" + "=" * 80)
    print("Exercise 7: Verify Solution")
    print("=" * 80)
    print("Is (5, 3) a solution?")
    result7 = exercise_7()
    expected7 = True
    if result7 is not None and result7 == expected7:
        print(f"✓ Correct! (5, 3) is a solution")
        passed += 1
    else:
        print(f"✗ Incorrect. Expected: {expected7}, Got: {result7}")
        print("Hint: Check if 5+3=8 and 2(5)-3=7")
    
    # Test Exercise 8
    print("\n" + "=" * 80)
    print("Exercise 8: Parallel Lines")
    print("=" * 80)
    print("Original: y = 2x + 3")
    print("Parallel line through (0, -1)")
    result8 = exercise_8()
    expected8 = -1.0
    if result8 is not None and abs(result8 - expected8) < 0.01:
        print(f"✓ Correct! y-intercept = {result8}")
        passed += 1
    else:
        print(f"✗ Incorrect. Expected: {expected8}, Got: {result8}")
        print("Hint: Parallel lines have same slope, use point (0, -1)")
    
    # Test Exercise 9
    print("\n" + "=" * 80)
    print("Exercise 9: Intersection Point")
    print("=" * 80)
    print("Line 1: y = x + 1")
    print("Line 2: y = -x + 5")
    result9 = exercise_9()
    expected9 = (2.0, 3.0)
    if result9 is not None:
        if abs(result9[0] - expected9[0]) < 0.01 and abs(result9[1] - expected9[1]) < 0.01:
            print(f"✓ Correct! Intersection at {result9}")
            passed += 1
        else:
            print(f"✗ Incorrect. Expected: {expected9}, Got: {result9}")
    else:
        print(f"✗ Incorrect. Expected: {expected9}, Got: None")
        print("Hint: Set x + 1 = -x + 5 and solve for x")
    
    # Test Exercise 10
    print("\n" + "=" * 80)
    print("Exercise 10: Distance from Origin")
    print("=" * 80)
    print("Point: (3, 4)")
    result10 = exercise_10()
    expected10 = 5.0
    if result10 is not None and abs(result10 - expected10) < 0.01:
        print(f"✓ Correct! Distance = {result10}")
        passed += 1
    else:
        print(f"✗ Incorrect. Expected: {expected10}, Got: {result10}")
        print("Hint: Use sqrt(3² + 4²) or np.sqrt(9 + 16)")
    
    # Summary
    print("\n" + "=" * 80)
    print(f"RESULTS: {passed}/{total} exercises correct")
    print("=" * 80)
    
    if passed == total:
        print("🎉 Perfect score! You've mastered linear equations!")
    elif passed >= 7:
        print("👍 Great job! Review the incorrect ones and try again.")
    elif passed >= 5:
        print("📚 Good effort! Keep practicing to improve.")
    else:
        print("💪 Keep working on it! Check the hints above.")
    
    print("\nFor detailed solutions, see: linear_equations_exercise_solutions.py")


if __name__ == "__main__":
    test_solutions()
