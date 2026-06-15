from graphics import *

def plot_logistic():
    # Print program introduction text to the terminal
    print("This Program illustrates a chaotic function")
    
    # Prompt user for parameters via the terminal
    n = int(input("How many numbers should I print? "))
    x = float(input("Enter a value between 0 and 1: "))
    
    # Setup window
    win = GraphWin("Question 3: Logistic Points", 600, 400)
    
    # x ranges dynamically based on user input, y ranges from -0.1 to 1.1 (outputs)
    win.setCoords(-5, -0.1, n + 5, 1.1)
    
    # Draw simple X and Y axes
    Line(Point(0, 0), Point(n, 0)).draw(win) # Horizontal X Axis
    Line(Point(0, 0), Point(0, 1)).draw(win)  # Vertical Y Axis
    
    # Set the growth rate constant that causes chaotic behavior
    r = 3.9      
    
    # Plot our initial starting point at step 0
    win.plot(0, x, "blue")
    
    # Loop exactly the number of times requested by the user
    for i in range(1, n + 1):
        # The Logistic Equation formula
        x = r * x * (1 - x)
        
        # Plot individual points where i is the x-axis step and x is the y-axis height
        win.plot(i, x, "blue")
        
    win.getMouse()
    win.close()

if __name__ == "__main__":
    plot_logistic()