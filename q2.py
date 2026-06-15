from graphics import *
import math

def draw_polygon():
    # Look closely at your terminal console when you run this!
    n = int(input("Enter number of sides: "))
    radius = float(input("Enter radius: "))
    
    # Setup window
    win = GraphWin("Regular Polygon - Flat Bottom", 400, 400)
    win.setCoords(-radius*1.5, -radius*1.5, radius*1.5, radius*1.5)
    
    # --- QUESTION 2 CHANGES START HERE ---
    # Calculate the angle span of a single side in radians
    angle_step = (2 * math.pi) / n
    
    # ROTATION LOGIC OFFSET:
    # 1. math.pi / 2 rotates the shape 90 degrees.
    # 2. Adding (angle_step / 2) centers the bottom face flat horizontally.
    rotation_offset = (math.pi / 2) + (angle_step / 2)
    
    # Calculate vertices
    vertices = []
    for i in range(n):
        theta = (i * angle_step) + rotation_offset
        
        x = radius * math.cos(theta)
        y = radius * math.sin(theta)
        vertices.append(Point(x, y))
    
    # Draw polygon
    poly = Polygon(vertices)
    poly.setFill("lightgreen")   # Changed color to easily distinguish Q2 from Q1
    poly.setOutline("black")
    poly.draw(win)
    
    win.getMouse()
    win.close()

if __name__ == "__main__":
    draw_polygon()