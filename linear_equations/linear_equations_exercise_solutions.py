"""
Linear Equations - Exercise Solutions

Complete solutions with step-by-step explanations.
Run this file to see all solutions.
"""

import numpy as np


def exercise_1():
    """
    Exercise 1: Simple Linear Equation
    Solve for x: 5x - 7 = 18
    
    Expected result: 5.0
    """
    print("\n" + "=" * 80)
    print("SOLUTION 1: Simple Linear Equation")
    print("=" * 80)
    print("\nProblem: 5x - 7 = 18")
    
    print("\nStep 1: Add 7 to both sides")
    print("        5x - 7 + 7 = 18 + 7")
    print("        5x = 25")
    
    print("\nStep 2: Divide both sides by 5")
    print("        5x/5 = 25/5")
    print("        x = 5")
    
    x = 5.0
    
    print(f"\n✓ Solution: x = {x}")
    print(f"\nVerification: 5({x}) - 7 = {5*x - 7} ✓")
    
    return x


def exercise_2():
    """
    Exercise 2: Real-life Example - Phone Plan 📱
    A phone plan charges $30 per month plus $0.10 per text message.
    If your bill is $45, how many text messages did you send?
    
    Expected result: 150
    """
    print("\n" + "=" * 80)
    print("SOLUTION 2: Phone Plan Problem 📱")
    print("=" * 80)
    print("\nProblem:")
    print("   Base fee: $30/month")
    print("   Cost per text: $0.10")
    print("   Total bill: $45")
    print("   Find: Number of text messages")
    
    print("\nStep 1: Write the equation")
    print("        y = 0.10x + 30")
    print("        where y = total cost, x = number of texts")
    
    print("\nStep 2: Substitute y = 45")
    print("        45 = 0.10x + 30")
    
    print("\nStep 3: Subtract 30 from both sides")
    print("        45 - 30 = 0.10x")
    print("        15 = 0.10x")
    
    print("\nStep 4: Divide by 0.10")
    print("        x = 15 / 0.10")
    print("        x = 150")
    
    x = 150
    
    print(f"\n✓ Solution: {x} text messages")
    print(f"\nVerification: 0.10({x}) + 30 = {0.10*x + 30} ✓")
    
    return x


def exercise_3():
    """
    Exercise 3: Slope Calculation
    Calculate the slope between points (2, 3) and (5, 12).
    
    Expected result: 3.0
    """
    print("\n" + "=" * 80)
    print("SOLUTION 3: Slope Calculation")
    print("=" * 80)
    print("\nProblem: Find slope between (2, 3) and (5, 12)")
    
    x1, y1 = 2, 3
    x2, y2 = 5, 12
    
    print("\nStep 1: Use the slope formula")
    print("        m = (y₂ - y₁)/(x₂ - x₁)")
    
    print(f"\nStep 2: Substitute values")
    print(f"        m = ({y2} - {y1})/({x2} - {x1})")
    print(f"        m = {y2 - y1}/{x2 - x1}")
    
    m = (y2 - y1) / (x2 - x1)
    
    print(f"        m = {m}")
    
    print(f"\n✓ Solution: Slope = {m}")
    print(f"\n💡 Interpretation: For every 1 unit right, go {m} units up")
    
    return m


def exercise_4():
    """
    Exercise 4: Perpendicular Lines
    If a line L₁ has a slope of -1/3, what is the slope of a line L₂
    that is perpendicular to L₁?
    
    Expected result: 3.0
    """
    print("\n" + "=" * 80)
    print("SOLUTION 4: Perpendicular Lines")
    print("=" * 80)
    print("\nProblem: Find perpendicular slope to -1/3")
    
    slope_L1 = -1/3
    
    print("\nKey Concept: Perpendicular lines have negative reciprocal slopes")
    print(f"\nStep 1: Original slope = {slope_L1}")
    
    print("\nStep 2: Take the reciprocal")
    print(f"        -1/3 → -3/1 = -3")
    
    print("\nStep 3: Change the sign (negative reciprocal)")
    print(f"        -3 → 3")
    
    slope_L2 = -1 / slope_L1
    
    print(f"\n✓ Solution: Perpendicular slope = {slope_L2}")
    print(f"\nVerification: {slope_L1} × {slope_L2} = {slope_L1 * slope_L2} ✓")
    
    return slope_L2


def exercise_5():
    """
    Exercise 5: System of Equations - Movie Theater 🎫
    Solve the system:
        3x + 2y = 44
        2x + 3y = 41
    
    Expected result: (10.0, 7.0)
    """
    print("\n" + "=" * 80)
    print("SOLUTION 5: Movie Theater System 🎫")
    print("=" * 80)
    print("\nProblem:")
    print("   3x + 2y = 44  (3 adult + 2 child = $44)")
    print("   2x + 3y = 41  (2 adult + 3 child = $41)")
    
    A = np.array([[3, 2],
                  [2, 3]], dtype=float)
    B = np.array([[44],
                  [41]], dtype=float)
    
    print("\nStep 1: Set up matrix equation AX = B")
    print(f"\nA = \n{A}")
    print(f"\nB = \n{B}")
    
    print("\nStep 2: Solve using np.linalg.solve()")
    X = np.linalg.solve(A, B)
    
    x = X[0, 0]
    y = X[1, 0]
    
    print(f"\nX = \n{X}")
    print(f"\nx = {x} (adult ticket)")
    print(f"y = {y} (child ticket)")
    
    print(f"\n✓ Solution: Adult = ${x:.0f}, Child = ${y:.0f}")
    
    print(f"\nVerification:")
    print(f"   Equation 1: 3({x:.0f}) + 2({y:.0f}) = {3*x + 2*y:.0f} ✓")
    print(f"   Equation 2: 2({x:.0f}) + 3({y:.0f}) = {2*x + 3*y:.0f} ✓")
    
    return (x, y)


def exercise_6():
    """
    Exercise 6: Slope-Intercept Form
    Convert 4x + 2y = 10 to slope-intercept form and find the slope.
    
    Expected result: -2.0
    """
    print("\n" + "=" * 80)
    print("SOLUTION 6: Slope-Intercept Form")
    print("=" * 80)
    print("\nProblem: Convert 4x + 2y = 10 to y = mx + b")
    
    print("\nStep 1: Isolate the y term")
    print("        4x + 2y = 10")
    print("        2y = -4x + 10  (subtract 4x)")
    
    print("\nStep 2: Divide by 2")
    print("        y = -4x/2 + 10/2")
    print("        y = -2x + 5")
    
    slope = -2.0
    y_intercept = 5.0
    
    print(f"\n✓ Solution: y = {slope}x + {y_intercept}")
    print(f"\n   Slope (m) = {slope}")
    print(f"   Y-intercept (b) = {y_intercept}")
    
    print("\n💡 Interpretation:")
    print(f"   For every 1 unit right, go {abs(slope)} units down")
    
    return slope


def exercise_7():
    """
    Exercise 7: Verify Linear Equation Solution
    Verify that x = 5, y = 3 is a solution to:
        x + y = 8
        2x - y = 7
    
    Expected result: True
    """
    print("\n" + "=" * 80)
    print("SOLUTION 7: Verify Solution")
    print("=" * 80)
    print("\nProblem: Is (5, 3) a solution?")
    print("   Equation 1: x + y = 8")
    print("   Equation 2: 2x - y = 7")
    
    x, y = 5, 3
    
    print(f"\nStep 1: Check equation 1")
    eq1_left = x + y
    eq1_right = 8
    eq1_satisfied = (eq1_left == eq1_right)
    print(f"        {x} + {y} = {eq1_left}")
    print(f"        {eq1_left} == {eq1_right}? {eq1_satisfied} ✓")
    
    print(f"\nStep 2: Check equation 2")
    eq2_left = 2*x - y
    eq2_right = 7
    eq2_satisfied = (eq2_left == eq2_right)
    print(f"        2({x}) - {y} = {eq2_left}")
    print(f"        {eq2_left} == {eq2_right}? {eq2_satisfied} ✓")
    
    result = eq1_satisfied and eq2_satisfied
    
    print(f"\n✓ Solution: {result} - ({x}, {y}) IS a solution")
    
    return result


def exercise_8():
    """
    Exercise 8: Parallel Lines
    Given L₁: y = 2x + 3
    Find y-intercept of parallel line L₂ through (0, -1)
    
    Expected result: -1.0
    """
    print("\n" + "=" * 80)
    print("SOLUTION 8: Parallel Lines")
    print("=" * 80)
    print("\nProblem:")
    print("   Original line L₁: y = 2x + 3")
    print("   Find parallel line through (0, -1)")
    
    print("\nKey Concept: Parallel lines have the same slope")
    
    print("\nStep 1: Identify slope of L₁")
    slope = 2
    print(f"        Slope of L₁ = {slope}")
    
    print("\nStep 2: Parallel line has same slope")
    print(f"        Slope of L₂ = {slope}")
    
    print("\nStep 3: Use point (0, -1)")
    print("        Since x = 0, the y-value is the y-intercept")
    y_intercept = -1.0
    
    print(f"\n✓ Solution: L₂ equation is y = {slope}x + {y_intercept}")
    print(f"\n   Y-intercept = {y_intercept}")
    
    print("\nVerification: Point (0, -1) on line?")
    print(f"   y = {slope}(0) + {y_intercept} = {y_intercept} ✓")
    
    return y_intercept


def exercise_9():
    """
    Exercise 9: Intersection Point
    Find intersection of:
        Line 1: y = x + 1
        Line 2: y = -x + 5
    
    Expected result: (2.0, 3.0)
    """
    print("\n" + "=" * 80)
    print("SOLUTION 9: Intersection Point")
    print("=" * 80)
    print("\nProblem:")
    print("   Line 1: y = x + 1")
    print("   Line 2: y = -x + 5")
    
    print("\nStep 1: Set the equations equal")
    print("        x + 1 = -x + 5")
    
    print("\nStep 2: Solve for x")
    print("        x + x = 5 - 1")
    print("        2x = 4")
    print("        x = 2")
    
    x = 2.0
    
    print("\nStep 3: Find y using either equation")
    print(f"        y = {x} + 1")
    print(f"        y = 3")
    
    y = x + 1
    
    print(f"\n✓ Solution: Intersection at ({x}, {y})")
    
    print("\nVerification:")
    print(f"   Line 1: y = {x} + 1 = {x + 1} ✓")
    print(f"   Line 2: y = -{x} + 5 = {-x + 5} ✓")
    
    return (x, y)


def exercise_10():
    """
    Exercise 10: Distance from Origin
    Calculate distance from (0, 0) to (3, 4)
    
    Expected result: 5.0
    """
    print("\n" + "=" * 80)
    print("SOLUTION 10: Distance from Origin")
    print("=" * 80)
    print("\nProblem: Distance from (0, 0) to (3, 4)")
    
    x1, y1 = 0, 0
    x2, y2 = 3, 4
    
    print("\nStep 1: Use distance formula")
    print("        d = √((x₂-x₁)² + (y₂-y₁)²)")
    
    print(f"\nStep 2: Substitute values")
    print(f"        d = √(({x2}-{x1})² + ({y2}-{y1})²)")
    print(f"        d = √({x2}² + {y2}²)")
    print(f"        d = √({x2**2} + {y2**2})")
    print(f"        d = √{x2**2 + y2**2}")
    
    distance = np.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    
    print(f"        d = {distance}")
    
    print(f"\n✓ Solution: Distance = {distance}")
    
    print("\n💡 Note: This is a 3-4-5 Pythagorean triple!")
    
    return distance


# ============================================================================
# Run all solutions
# ============================================================================

def show_all_solutions():
    """Display all solutions"""
    
    print("=" * 80)
    print("LINEAR EQUATIONS - COMPLETE SOLUTIONS")
    print("=" * 80)
    
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    exercise_7()
    exercise_8()
    exercise_9()
    exercise_10()
    
    print("\n" + "=" * 80)
    print("SUMMARY TABLE")
    print("=" * 80)
    print("\n┌──────────┬─────────────────────────────────────┬──────────────┐")
    print("│ Exercise │ Problem                             │ Answer       │")
    print("├──────────┼─────────────────────────────────────┼──────────────┤")
    print("│    1     │ 5x - 7 = 18                         │ x = 5.0      │")
    print("│    2     │ Phone plan problem                  │ 150 texts    │")
    print("│    3     │ Slope (2,3) to (5,12)               │ m = 3.0      │")
    print("│    4     │ Perpendicular to -1/3               │ m = 3.0      │")
    print("│    5     │ Movie theater system                │ (10.0, 7.0)  │")
    print("│    6     │ Slope-intercept form                │ m = -2.0     │")
    print("│    7     │ Verify (5, 3) solution              │ True         │")
    print("│    8     │ Parallel line y-intercept           │ b = -1.0     │")
    print("│    9     │ Intersection point                  │ (2.0, 3.0)   │")
    print("│   10     │ Distance from origin                │ d = 5.0      │")
    print("└──────────┴─────────────────────────────────────┴──────────────┘")
    
    print("\n" + "=" * 80)
    print("KEY CONCEPTS SUMMARY")
    print("=" * 80)
    
    print("\n1. Solving Linear Equations:")
    print("   • Use inverse operations to isolate the variable")
    print("   • Always verify your answer by substituting back")
    
    print("\n2. Slope Formula:")
    print("   • m = (y₂ - y₁)/(x₂ - x₁) = rise/run")
    print("   • Positive slope: line goes up")
    print("   • Negative slope: line goes down")
    
    print("\n3. Slope-Intercept Form:")
    print("   • y = mx + b")
    print("   • m = slope (rate of change)")
    print("   • b = y-intercept (starting value)")
    
    print("\n4. Parallel Lines:")
    print("   • Same slope: m₁ = m₂")
    
    print("\n5. Perpendicular Lines:")
    print("   • Negative reciprocal slopes: m₁ × m₂ = -1")
    
    print("\n6. Systems of Equations:")
    print("   • Can be solved using NumPy: np.linalg.solve(A, B)")
    print("   • Solution is the intersection point of the lines")
    
    print("\n7. Distance Formula:")
    print("   • d = √((x₂-x₁)² + (y₂-y₁)²)")
    
    print("\n" + "=" * 80)
    print("All solutions completed!")
    print("=" * 80)


if __name__ == "__main__":
    show_all_solutions()
