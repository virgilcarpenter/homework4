from graphics import *
import math

def draw_polygon():
    n = int(input("Enter number of sides: "))
    radius = float(input("Enter radius: "))
    
    # Setup window
    win = GraphWin("Regular Polygon", 400, 400)
    win.setCoords(-radius*1.5, -radius*1.5, radius*1.5, radius*1.5)
    
    # Calculate vertices
    vertices = []
    for i in range(n):
        theta = (2 * math.pi * i) / n
        x = radius * math.cos(theta)
        y = radius * math.sin(theta)
        vertices.append(Point(x, y))
    
    # Draw polygon
    poly = Polygon(vertices)
    poly.setFill("lightblue")   # Added color so it is easily visible
    poly.setOutline("black")
    poly.draw(win)
    
    win.getMouse()
    win.close()

if __name__ == "__main__":
    draw_polygon()