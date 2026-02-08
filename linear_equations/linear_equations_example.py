"""
Linear Equations - Step by Step Examples
=========================================

This module demonstrates various approaches to solving linear equations
with detailed explanations and visualizations.

Run this file to see all examples with explanations.
"""

import numpy as np
import matplotlib.pyplot as plt


print("=" * 80)
print("LINEAR EQUATIONS - COMPREHENSIVE EXAMPLES")
print("=" * 80)
print("\nLearn by following these step-by-step examples!\n")


# =============================================================================
# EXAMPLE 1: Simple Linear Equation (One Variable)
# =============================================================================
print("=" * 80)
print("EXAMPLE 1: Simple Linear Equation (One Variable)")
print("=" * 80)
print("\n📝 Problem: Solve for x in the equation: 3x + 5 = 14")
print("\n" + "-" * 80)

print("\nStep 1: Isolate the term with x by subtracting 5 from both sides")
print("        3x + 5 - 5 = 14 - 5")
print("        3x = 9")

print("\nStep 2: Divide both sides by 3")
print("        3x/3 = 9/3")
print("        x = 3")

# Verification
x = 3
result = 3 * x + 5
print(f"\n✓ Solution: x = {x}")
print(f"\nVerification: 3({x}) + 5 = {result} ✓")
print("\n💡 Key Concept: Use inverse operations to isolate the variable")


# =============================================================================
# EXAMPLE 2: Real-life Example - Taxi Fare 🚕
# =============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 2: Real-life Example - Taxi Fare 🚕")
print("=" * 80)
print("\n📝 Problem:")
print("   • Base fee: $5 (you pay this even if you go nowhere)")
print("   • Cost per mile: $2 per mile")
print("\n   Question: How much does a 10-mile trip cost?")
print("\n" + "-" * 80)

print("\nStep 1: Identify the variables")
print("        Let x = miles traveled")
print("        Let y = total cost")

print("\nStep 2: Write the equation")
print("        y = 2x + 5")
print("        ↑   ↑↑   ↑")
print("        │   ││   └─ base fee")
print("        │   │└───── miles traveled")
print("        │   └────── cost per mile")
print("        └────────── total cost")

print("\nStep 3: Substitute x = 10 miles")
print("        y = 2(10) + 5")
print("        y = 20 + 5")
print("        y = 25")

print("\n✓ Solution: A 10-mile trip costs $25")

print("\nStep 4: Check with different distances")
distances = [0, 3, 5, 10]
for d in distances:
    cost = 2 * d + 5
    print(f"        {d} miles → ${cost}")

print("\n💡 Key Concept: y = mx + b")
print("   • m = 2 (slope/rate: $2 per mile)")
print("   • b = 5 (y-intercept: base fee)")

# Visualize
x_vals = np.linspace(0, 15, 100)
y_vals = 2 * x_vals + 5

plt.figure(figsize=(10, 6))
plt.plot(x_vals, y_vals, 'b-', linewidth=2, label='Cost: y = 2x + 5')
plt.scatter([0, 10], [5, 25], color='red', s=150, zorder=5)
plt.text(0, 5, '  Start: $5\n  (base fee)', fontsize=10, va='bottom')
plt.text(10, 25, '  10 miles: $25', fontsize=10, va='bottom')
plt.axhline(y=0, color='k', linewidth=0.5)
plt.axvline(x=0, color='k', linewidth=0.5)
plt.grid(True, alpha=0.3)
plt.xlabel('Miles Traveled', fontsize=12)
plt.ylabel('Total Cost ($)', fontsize=12)
plt.title('Taxi Fare: y = 2x + 5', fontsize=14, fontweight='bold')
plt.legend()
plt.tight_layout()
plt.savefig('linear_equations/example_1_taxi.png', dpi=150)
print("\n✓ Graph saved as 'example_1_taxi.png'")


# =============================================================================
# EXAMPLE 3: Understanding Slope and Y-Intercept
# =============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 3: Understanding Slope and Y-Intercept")
print("=" * 80)
print("\n📝 Equation: y = 3x - 2")
print("\n" + "-" * 80)

print("\nStep 1: Identify the slope (m) and y-intercept (b)")
print("        y = mx + b")
print("        y = 3x - 2")
print("        ↓   ↓   ↓")
print("        m = 3 (slope)")
print("        b = -2 (y-intercept)")

print("\nStep 2: What does the slope mean?")
print("        Slope = 3 = 3/1 = rise/run")
print("        For every 1 unit right → go 3 units up")

print("\nStep 3: What does the y-intercept mean?")
print("        b = -2 means the line crosses the y-axis at (0, -2)")

print("\nStep 4: Calculate some points")
x_points = [-2, -1, 0, 1, 2]
print("\n        x  |  y = 3x - 2  |  Point")
print("        " + "-" * 35)
for x in x_points:
    y = 3 * x - 2
    print(f"        {x:2d} |  y = 3({x:2d}) - 2 = {y:3d} | ({x:2d}, {y:3d})")

print("\n💡 Key Concept:")
print("   • Positive slope → line goes up from left to right")
print("   • Negative slope → line goes down from left to right")
print("   • Larger slope → steeper line")

# Visualize
x_range = np.linspace(-3, 3, 100)
y_line = 3 * x_range - 2

plt.figure(figsize=(10, 6))
plt.plot(x_range, y_line, 'b-', linewidth=2, label='y = 3x - 2')
plt.scatter([0], [-2], color='red', s=150, zorder=5, label='y-intercept (0, -2)')
plt.scatter(x_points, [3*x - 2 for x in x_points], color='green', s=80, zorder=5, label='Points')

# Show slope triangle
plt.plot([0, 1], [(-2), (-2)], 'orange', linewidth=2, linestyle='--')
plt.plot([1, 1], [(-2), 1], 'orange', linewidth=2, linestyle='--')
plt.text(0.5, -2.5, 'run = 1', fontsize=10, ha='center')
plt.text(1.3, -0.5, 'rise = 3', fontsize=10)

plt.axhline(y=0, color='k', linewidth=0.5)
plt.axvline(x=0, color='k', linewidth=0.5)
plt.grid(True, alpha=0.3)
plt.xlabel('x', fontsize=12)
plt.ylabel('y', fontsize=12)
plt.title('Slope and Y-Intercept: y = 3x - 2', fontsize=14, fontweight='bold')
plt.legend()
plt.xlim(-3, 3)
plt.ylim(-8, 8)
plt.tight_layout()
plt.savefig('linear_equations/example_2_slope.png', dpi=150)
print("\n✓ Graph saved as 'example_2_slope.png'")


# =============================================================================
# EXAMPLE 4: Calculating Slope Between Two Points
# =============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 4: Calculating Slope Between Two Points")
print("=" * 80)
print("\n📝 Problem: Find the slope between points (1, 2) and (4, 8)")
print("\n" + "-" * 80)

print("\nStep 1: Use the slope formula")
print("        m = (y₂ - y₁)/(x₂ - x₁)")
print("        m = rise/run")

print("\nStep 2: Identify the coordinates")
x1, y1 = 1, 2
x2, y2 = 4, 8
print(f"        Point 1: (x₁, y₁) = ({x1}, {y1})")
print(f"        Point 2: (x₂, y₂) = ({x2}, {y2})")

print("\nStep 3: Calculate the differences")
print(f"        y₂ - y₁ = {y2} - {y1} = {y2 - y1} (rise)")
print(f"        x₂ - x₁ = {x2} - {x1} = {x2 - x1} (run)")

print("\nStep 4: Calculate the slope")
slope = (y2 - y1) / (x2 - x1)
print(f"        m = {y2 - y1}/{x2 - x1} = {slope}")

print(f"\n✓ Solution: The slope is {slope}")
print("\n💡 Interpretation: For every 1 unit right, go 2 units up")

# Visualize
plt.figure(figsize=(10, 6))
x_vals = np.array([x1, x2])
y_vals = np.array([y1, y2])

# Extend the line
x_extended = np.linspace(0, 5, 100)
y_extended = slope * (x_extended - x1) + y1

plt.plot(x_extended, y_extended, 'b-', linewidth=2, alpha=0.5, label='Line through points')
plt.scatter(x_vals, y_vals, color='red', s=150, zorder=5)
plt.text(x1, y1, f'  ({x1}, {y1})', fontsize=12, va='bottom')
plt.text(x2, y2, f'  ({x2}, {y2})', fontsize=12, va='bottom')

# Draw rise and run
plt.plot([x1, x2], [y1, y1], 'g--', linewidth=2, label=f'Run = {x2 - x1}')
plt.plot([x2, x2], [y1, y2], 'r--', linewidth=2, label=f'Rise = {y2 - y1}')
plt.text((x1 + x2)/2, y1 - 0.5, f'run = {x2 - x1}', fontsize=10, ha='center')
plt.text(x2 + 0.3, (y1 + y2)/2, f'rise = {y2 - y1}', fontsize=10)

plt.axhline(y=0, color='k', linewidth=0.5)
plt.axvline(x=0, color='k', linewidth=0.5)
plt.grid(True, alpha=0.3)
plt.xlabel('x', fontsize=12)
plt.ylabel('y', fontsize=12)
plt.title(f'Slope Calculation: m = {slope}', fontsize=14, fontweight='bold')
plt.legend()
plt.xlim(-0.5, 5)
plt.ylim(-1, 10)
plt.tight_layout()
plt.savefig('linear_equations/example_3_slope_calc.png', dpi=150)
print("\n✓ Graph saved as 'example_3_slope_calc.png'")


# =============================================================================
# EXAMPLE 5: System of Two Equations - Substitution Method
# =============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 5: System of Two Equations - Substitution Method")
print("=" * 80)
print("\n📝 Problem: Solve the system:")
print("        x + y = 10     ... (1)")
print("        2x - y = 5     ... (2)")
print("\n" + "-" * 80)

print("\nStep 1: Solve equation (1) for y")
print("        x + y = 10")
print("        y = 10 - x")

print("\nStep 2: Substitute y = 10 - x into equation (2)")
print("        2x - y = 5")
print("        2x - (10 - x) = 5")
print("        2x - 10 + x = 5")
print("        3x - 10 = 5")

print("\nStep 3: Solve for x")
print("        3x = 5 + 10")
print("        3x = 15")
print("        x = 5")

print("\nStep 4: Substitute x = 5 back into y = 10 - x")
print("        y = 10 - 5")
print("        y = 5")

x_sol, y_sol = 5, 5
print(f"\n✓ Solution: (x, y) = ({x_sol}, {y_sol})")

# Verification
eq1_check = x_sol + y_sol
eq2_check = 2 * x_sol - y_sol
print(f"\nVerification:")
print(f"    Equation (1): {x_sol} + {y_sol} = {eq1_check} ✓")
print(f"    Equation (2): 2({x_sol}) - {y_sol} = {eq2_check} ✓")

print("\n💡 Key Concept: Substitution works well when one equation")
print("   is already solved (or easy to solve) for one variable")


# =============================================================================
# EXAMPLE 6: System of Two Equations - Elimination Method
# =============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 6: System of Two Equations - Elimination Method")
print("=" * 80)
print("\n📝 Problem: Solve the system:")
print("        3x + 2y = 16   ... (1)")
print("        5x - 2y = 8    ... (2)")
print("\n" + "-" * 80)

print("\nStep 1: Notice that the coefficients of y are opposites (2 and -2)")
print("        We can eliminate y by adding the equations!")

print("\nStep 2: Add equation (1) and equation (2)")
print("        (3x + 2y) + (5x - 2y) = 16 + 8")
print("        3x + 5x + 2y - 2y = 24")
print("        8x = 24")

print("\nStep 3: Solve for x")
print("        x = 24/8")
print("        x = 3")

print("\nStep 4: Substitute x = 3 into equation (1)")
print("        3(3) + 2y = 16")
print("        9 + 2y = 16")
print("        2y = 7")
print("        y = 3.5")

x_sol, y_sol = 3, 3.5
print(f"\n✓ Solution: (x, y) = ({x_sol}, {y_sol})")

# Verification
eq1_check = 3 * x_sol + 2 * y_sol
eq2_check = 5 * x_sol - 2 * y_sol
print(f"\nVerification:")
print(f"    Equation (1): 3({x_sol}) + 2({y_sol}) = {eq1_check} ✓")
print(f"    Equation (2): 5({x_sol}) - 2({y_sol}) = {eq2_check} ✓")

print("\n💡 Key Concept: Elimination works well when coefficients")
print("   of one variable are equal or opposites")


# =============================================================================
# EXAMPLE 7: Graphical Interpretation of Systems
# =============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 7: Graphical Interpretation - Intersection Point")
print("=" * 80)
print("\n📝 System:")
print("        y = x + 1      ... (1)")
print("        y = -x + 5     ... (2)")
print("\n" + "-" * 80)

print("\nStep 1: Each equation represents a line")
print("        Line 1: slope = 1, y-intercept = 1")
print("        Line 2: slope = -1, y-intercept = 5")

print("\nStep 2: The solution is where the lines intersect")
print("        Set the equations equal:")
print("        x + 1 = -x + 5")
print("        2x = 4")
print("        x = 2")

print("\nStep 3: Find y by substituting x = 2")
print("        y = 2 + 1 = 3")

x_sol, y_sol = 2, 3
print(f"\n✓ Solution: ({x_sol}, {y_sol}) - the intersection point!")

# Visualize
x_range = np.linspace(-1, 6, 100)
y1 = x_range + 1
y2 = -x_range + 5

plt.figure(figsize=(10, 6))
plt.plot(x_range, y1, 'b-', linewidth=2, label='y = x + 1')
plt.plot(x_range, y2, 'r-', linewidth=2, label='y = -x + 5')
plt.scatter([x_sol], [y_sol], color='green', s=300, zorder=5, 
            marker='*', label=f'Solution: ({x_sol}, {y_sol})')
plt.axhline(y=0, color='k', linewidth=0.5)
plt.axvline(x=0, color='k', linewidth=0.5)
plt.grid(True, alpha=0.3)
plt.xlabel('x', fontsize=12)
plt.ylabel('y', fontsize=12)
plt.title('System of Equations: Intersection Point', fontsize=14, fontweight='bold')
plt.legend(fontsize=11)
plt.xlim(-1, 6)
plt.ylim(-1, 7)
plt.tight_layout()
plt.savefig('linear_equations/example_4_system.png', dpi=150)
print("\n✓ Graph saved as 'example_4_system.png'")

print("\n💡 Key Concept: The solution to a system of linear equations")
print("   is the point where the lines intersect (if they intersect)")


# =============================================================================
# EXAMPLE 8: Parallel and Perpendicular Lines
# =============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 8: Parallel and Perpendicular Lines")
print("=" * 80)
print("\n" + "-" * 80)

print("\n🔵 PARALLEL LINES:")
print("\nOriginal line: y = 2x + 3")
print("\nParallel lines have the SAME slope")
print("Parallel line: y = 2x - 1")
print("\nBoth have slope = 2")

print("\n🔴 PERPENDICULAR LINES:")
print("\nOriginal line: y = 2x + 3 (slope = 2)")
print("\nPerpendicular lines have NEGATIVE RECIPROCAL slopes")
print("Step 1: Take the reciprocal: 2 → 1/2")
print("Step 2: Change the sign: 1/2 → -1/2")
print("\nPerpendicular line: y = -1/2 x + 1 (slope = -1/2)")

print("\n✓ Check: 2 × (-1/2) = -1 ✓")

# Visualize
x_range = np.linspace(-2, 4, 100)
original = 2 * x_range + 3
parallel = 2 * x_range - 1
perpendicular = -0.5 * x_range + 1

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Parallel lines
ax1.plot(x_range, original, 'b-', linewidth=2, label='y = 2x + 3')
ax1.plot(x_range, parallel, 'r--', linewidth=2, label='y = 2x - 1')
ax1.axhline(y=0, color='k', linewidth=0.5)
ax1.axvline(x=0, color='k', linewidth=0.5)
ax1.grid(True, alpha=0.3)
ax1.set_xlabel('x', fontsize=12)
ax1.set_ylabel('y', fontsize=12)
ax1.set_title('Parallel Lines (same slope)', fontsize=13, fontweight='bold')
ax1.legend()
ax1.set_xlim(-2, 4)
ax1.set_ylim(-5, 10)

# Perpendicular lines
ax2.plot(x_range, original, 'b-', linewidth=2, label='y = 2x + 3')
ax2.plot(x_range, perpendicular, 'g-', linewidth=2, label='y = -1/2 x + 1')
ax2.axhline(y=0, color='k', linewidth=0.5)
ax2.axvline(x=0, color='k', linewidth=0.5)
ax2.grid(True, alpha=0.3)
ax2.set_xlabel('x', fontsize=12)
ax2.set_ylabel('y', fontsize=12)
ax2.set_title('Perpendicular Lines (negative reciprocal slopes)', fontsize=13, fontweight='bold')
ax2.legend()
ax2.set_xlim(-2, 4)
ax2.set_ylim(-2, 8)

plt.tight_layout()
plt.savefig('linear_equations/example_5_parallel_perp.png', dpi=150)
print("\n✓ Graph saved as 'example_5_parallel_perp.png'")

print("\n💡 Key Concepts:")
print("   • Parallel: m₁ = m₂")
print("   • Perpendicular: m₁ × m₂ = -1")


# =============================================================================
# SUMMARY
# =============================================================================
print("\n" + "=" * 80)
print("SUMMARY - KEY CONCEPTS")
print("=" * 80)

print("\n1️⃣  LINEAR EQUATION FORM: y = mx + b")
print("   • m = slope (rate of change)")
print("   • b = y-intercept (starting value)")

print("\n2️⃣  SLOPE: m = (y₂ - y₁)/(x₂ - x₁) = rise/run")
print("   • Positive slope → line goes up")
print("   • Negative slope → line goes down")
print("   • Zero slope → horizontal line")

print("\n3️⃣  SOLVING SYSTEMS:")
print("   • Substitution: solve for one variable, substitute")
print("   • Elimination: add/subtract to eliminate a variable")
print("   • Graphical: find the intersection point")

print("\n4️⃣  SPECIAL LINES:")
print("   • Parallel: same slope (m₁ = m₂)")
print("   • Perpendicular: negative reciprocal slopes (m₁ × m₂ = -1)")

print("\n" + "=" * 80)
print("All examples completed! Check the saved graphs.")
print("=" * 80)
