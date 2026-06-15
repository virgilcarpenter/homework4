from graphics import *

def plot_logistic_lines():
    # Print program introduction text to the terminal
    print("This Program illustrates a chaotic function with line segments")
    
    # Prompt user for parameters via the terminal
    n = int(input("How many numbers should I print? "))
    x = float(input("Enter a value between 0 and 1: "))
    
    # Setup window
    win = GraphWin("Question 4: Logistic Line Graph", 600, 400)
    
    # x ranges dynamically based on user input, y ranges from -0.1 to 1.1 (outputs)
    win.setCoords(-5, -0.1, n + 5, 1.1)
    
    # Draw simple X and Y axes
    Line(Point(0, 0), Point(n, 0)).draw(win) # Horizontal X Axis
    Line(Point(0, 0), Point(0, 1)).draw(win)  # Vertical Y Axis
    
    # Set the growth rate constant that causes chaotic behavior
    r = 3.9      
    
    # QUESTION 4 CHANGE: Start our tracker for the previous point ---
    prev_point = Point(0, x)
    
    # Loop exactly the number of times requested
    for i in range(1, n + 1):
        # The Logistic Equation formula
        x = r * x * (1 - x)
        
        # Define the new current point coordinate
        curr_point = Point(i, x)
        
        # Draw a line segment connecting old to new
        graph_line = Line(prev_point, curr_point)
        graph_line.setOutline("red") # Using red to differentiate from Q3
        graph_line.draw(win)
        
        prev_point = curr_point
        
    win.getMouse()
    win.close()

if __name__ == "__main__":
    plot_logistic_lines()