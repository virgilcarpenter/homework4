from graphics import *
import os

def gui_logistic_graph():
    # Setup window to be a bit wider
    win = GraphWin("Question 5: Interactive Logistic Graph", 750, 450)
    
    # Custom coordinate system:
    win.setCoords(-40, -0.2, 110, 1.2)
    
    # Draw simple X and Y axes for the graphing region
    Line(Point(0, 0), Point(100, 0)).draw(win) # Horizontal X Axis (0 to 100 steps)
    Line(Point(0, 0), Point(0, 1)).draw(win)   # Vertical Y Axis (0.0 to 1.0 values)
    
    # Add small markers on the axis
    Text(Point(-3, 0), "0.0").draw(win)
    Text(Point(-3, 1), "1.0").draw(win)
    Text(Point(100, -0.05), "100").draw(win)

    # GUI CONTROL PANEL (on the left side of the window)
    # Title Label
    title = Text(Point(-20, 1.1), "Logistic Controls")
    title.setStyle("bold")
    title.draw(win)

    # Number of steps input elements
    Text(Point(-28, 0.8), "Steps (N):").draw(win)
    steps_box = Entry(Point(-12, 0.8), 5)
    steps_box.setText("100") # Default starting value
    steps_box.draw(win)

    # Starting value input elements
    Text(Point(-28, 0.6), "Initial X (0-1):").draw(win)
    x_box = Entry(Point(-12, 0.6), 5)
    x_box.setText("0.5") # Default starting value
    x_box.draw(win)

    # Create the interaction button (A clean rectangle outline)
    button_rect = Rectangle(Point(-32, 0.2), Point(-8, 0.4))
    button_rect.setFill("lightgray")
    button_rect.draw(win)
    
    # Label text placed perfectly inside the button area
    button_label = Text(Point(-20, 0.3), "Graph")
    button_label.setStyle("bold")
    button_label.draw(win)

    # --- CLICK DETECTION LOOP ---
    while True:
        click_point = win.getMouse()
        click_x = click_point.getX()
        click_y = click_point.getY()

        if click_x < 0 and click_y < 0.5:
            
            if button_label.getText() == "Graph":
                n = int(steps_box.getText())
                x_val = float(x_box.getText())
                r = 3.9      
                
                prev_point = Point(0, x_val)
                for i in range(1, n + 1):
                    x_val = r * x_val * (1 - x_val)
                    curr_point = Point(i, x_val)
                    
                    graph_line = Line(prev_point, curr_point)
                    graph_line.setOutline("purple")
                    graph_line.draw(win)
                    
                    prev_point = curr_point
                
                button_label.setText("Exit")
                button_rect.setFill("salmon")
                
            elif button_label.getText() == "Exit":
                break

    win.close()

if __name__ == "__main__":
    # My system was having some issues with the graphics window not opening so I added this because a mentor reccomended it.
    try:
        gui_logistic_graph()
    except Exception as e:
        print(f"Error running graph: {e}")