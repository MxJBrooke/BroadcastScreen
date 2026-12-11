"""
R2 Challange of the Week

Using Turtle Graphics Draw a Christmas Tree
"""

import turtle

# Starting at the bottom-left of the trunk, facing right
# 1. Draw the trunk
turtle.left(90)
turtle.forward(40)  # Right side of trunk
turtle.right(90)

# 2. Draw the right side of the 3 tree tiers (bottom to top)
# Bottom tier
turtle.forward(80)
turtle.left(135)
turtle.forward(85)
turtle.right(135)
