'''
Josiah Abercrombie
I have created a scene of a house, trees, flowers, bushes, and a sun. The draw_rectangle, draw_circle, and draw_triangle functions are used to create the shapes in the scene. 
Some changes include, deleting draw_scene as it was not needed, I can just call everything in def main. I deleted extra code, added a global variable for ground level, and added some extra detail with the flowers and windows. I am unsure how much we are supposed to alter it because I have been hearing some conflicting info about this assignment. I understand how to simplify code and how to improve your scene with that code. 
'''
# loads the Turtle graphics module
import turtle
import math

# This is the main() function that starts off the execution
GL = -100 #I added this global variable here so I did not have to keep changing the ground level in each function. I can just change it here and it will change the ground level for all of the functions that use it.
def main(): #Deleted draw_scene and just called everything in main.
    t, screen = setup_turtle()
    screen.bgcolor("skyblue")
    draw_grass(t, -800)
    draw_tree(t, -300)
    draw_tree(t, -250, size=70)
    draw_tree(t, -200)
    draw_tree(t, -150, size=70)
    draw_tree(t, -100)
    draw_house(t, 120, 200)
    draw_flower(t, 80)
    draw_flower(t, 60)
    draw_flower(t, 40)
    draw_flower(t, 20)
    draw_flower(t, 0)
    draw_forest_bushes(t, -350)
    draw_sun(t, 300)
    screen.mainloop()

#Given Code Below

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
    jump_to(t, -400, GL)
    draw_rectangle(t, 800, 400, "yellowgreen") #Grass

def draw_tree(t, x, size=50): #Pretty self explantory, I established tree_height and trunk_width for convience with ground level variable.
    trunk_width = 20
    tree_height = 100
    jump_to(t, x, tree_height + GL)
    draw_circle(t, size, "green") #Leaves
    draw_rectangle(t, trunk_width, tree_height, "sienna") #Tree trunk

def draw_house(t, x, size): #My most complex function, I use things like window_height_off_ground and door_height to make it easier to adjust the height of the windows and door. I also used the ground level variable to make it easier to adjust the height of the house overall.
    House_base = 200
    House_height = 100
    jump_to(t, x, House_height + GL)
    draw_triangle(t, size, "brown")  # Roof
    draw_rectangle(t, House_base, House_height, "yellow")  # House body
    Door_height = 60
    Window_height_off_ground = Door_height
    jump_to(t, x + 20, Door_height + GL)
    draw_rectangle(t, 30, Door_height, "blue")  # Door
    jump_to(t, x + 80, Window_height_off_ground + GL)
    draw_rectangle(t, 30, 30, "brown")  # Window 1 Frame, added for more detail
    jump_to(t, x + 82, Window_height_off_ground + GL - 2)
    draw_rectangle(t, 26, 26, "lightblue")  # Window 1 Glass
    jump_to(t, x + 140, Window_height_off_ground + GL)
    draw_rectangle(t, 30, 30, "brown")  # Window 2 Frame, added for more detail
    jump_to(t, x + 142, Window_height_off_ground + GL - 2)
    draw_rectangle(t, 26, 26, "lightblue")  # Window 2 Glass

def draw_flower(t, x, size=5, color="red"): #Pretty self explantory as well, pretty much the same as the tree. 
    Trunk_width = 2
    Flower_height = 10
    jump_to(t, x, Flower_height + GL)
    draw_circle(t, size, color) #Flower Petals
    draw_rectangle(t, Trunk_width, 10, "green") #Flower stem
    jump_to(t, x, Flower_height + GL + 2.5)
    draw_circle(t, size / 2, "yellow") #Flower Middle, added for more detail

def draw_forest_bushes(t, x, size=30, color="darkgreen"): #I wanted to make it so the trees on the left looked it was more of a forest so I added this code to make some bushes. 
    for i in range(10):  # Draw 10 bushes
        jump_to(t, x + i * 30, GL - 10)  # Slightly lower for overlapping effect
        draw_circle(t, size, color)

def draw_sun(t, x, size=50, color="yellow"): #I wanted to add something to the sky so I added this simple draw_sun function. 
    jump_to(t, x, 300 + GL)
    draw_circle(t, size, color)

# meaning when is file is run directly
if __name__ == "__main__":
    main()
