'''
Josiah Abercrombie
I have created a scene of a house, trees, flowers, bushes, and a sun. The draw_rectangle, draw_circle, and draw_triangle functions are used to create the shapes in the scene. 

'''

# loads the Turtle graphics module, which is a built-in library in Python
import turtle
import math

def setup_turtle():
    """Initialize turtle with standard settings"""
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen

def draw_rectangle(t, width, height, fill_color=None):
    """Draw a rectangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_triangle(t, size, fill_color=None):
    """Draw an equilateral triangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()

def draw_circle(t, radius, fill_color=None):
    """Draw a circle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    t.circle(radius)
    if fill_color:
        t.end_fill()
      
def jump_to(t, x, y):
    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()

#My code is below!

def draw_grass(t, x):
    Ground_level = -100 #I establish a ground level variable so I am able to easily adjust the height of everything in the scene. You said no statements outside function defintions I didn't know if it was okay to have this variable outside. If I am/was allowed to, I would have kept it outside because it would be easier to refer to. 
    jump_to(t, -400, Ground_level)
    draw_rectangle(t, 800, 400, "yellowgreen") #Grass

def draw_tree(t, x, size=50): #Pretty self explantory, I established tree_height and trunk_width for convience with ground level variable.
    Ground_level = -100
    trunk_width = 20
    tree_height = 100
    jump_to(t, x, tree_height + Ground_level)
    draw_circle(t, size, "green") #Leaves
    draw_rectangle(t, trunk_width, tree_height, "sienna") #Tree trunk

def draw_house(t, x, size=200): #My most complex function, I use things like window_height_off_ground and door_height to make it easier to adjust the height of the windows and door. I also used the ground level variable to make it easier to adjust the height of the house overall.
    Ground_level = -100
    House_base = 200
    House_height = 100
    jump_to(t, x, House_height + Ground_level)
    draw_triangle(t, size, "brown")  # Roof
    draw_rectangle(t, House_base, House_height, "yellow")  # House body
    Door_height = 60
    Window_height_off_ground = Door_height
    jump_to(t, x + 20, Door_height + Ground_level)
    draw_rectangle(t, 30, Door_height, "blue")  # Door
    jump_to(t, x + 80, Window_height_off_ground + Ground_level)
    draw_rectangle(t, 30, 30, "lightblue")  # Window 1
    jump_to(t, x + 140, Window_height_off_ground + Ground_level)
    draw_rectangle(t, 30, 30, "lightblue")  # Window 2

def draw_flower(t, x, size=5, color="red"): #Pretty self explantory as well, pretty much the same as the tree. 
    Ground_level = -100
    Trunk_width = 2
    Flower_height = 10
    jump_to(t, x, Flower_height + Ground_level)
    draw_circle(t, size, color) #Flower head
    draw_rectangle(t, Trunk_width, 10, "green") #Flower stem

def draw_forest_bushes(t, x, size=30, color="darkgreen"): #I wanted to make it so the trees on the left looked it was more of a forest so I added this code to make some bushes. 
    Ground_level = -100
    for i in range(10):  # Draw 10 bushes
        jump_to(t, x + i * 30, Ground_level - 10)  # Slightly lower for overlapping effect
        draw_circle(t, size, color)

def draw_sun(t, x, size=50, color="yellow"): #I wanted to add something to the sky so I added this simple draw_sun function. 
    Ground_level = -100
    jump_to(t, x, 300 + Ground_level)
    draw_circle(t, size, color)

#YOU MUST add function calls in this draw_scence function defintion
# to create your scence (No statements outside of function definiions)
def draw_scene(t):
    """Draw a colorful scene with various shapes"""
    # Set background color
    screen = t.getscreen()
    screen.bgcolor("skyblue")
    draw_grass(t, -800)
    draw_tree(t, -300)
    draw_tree(t, -250, size=70)
    draw_tree(t, -200)
    draw_tree(t, -150, size=70)
    draw_tree(t, -100)
    draw_house(t, 120)
    draw_flower(t, 80)
    draw_flower(t, 60)
    draw_flower(t, 40)
    draw_flower(t, 20)
    draw_flower(t, 0)
    draw_forest_bushes(t, -350)
    draw_sun(t, 300)

# This is the main() function that starts off the execution
def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()

# if this script is executed, call the main() function
# meaning when is file is run directly
if __name__ == "__main__":
    main()
