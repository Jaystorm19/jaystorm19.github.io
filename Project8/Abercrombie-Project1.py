from turtle import *
#setup
speed(100)
pensize(2)
bgcolor("lightblue")
x = 2

#Day/Night Cycle
if 6 < x < 19:
    bgcolor("lightblue")
else:
    bgcolor("darkblue")
# Draw Tree Trunk
penup ()
goto(-50,0)
color ("brown")
begin_fill()
tree_height = 150
for i in range (2):
    forward (20)
    left(90)
    forward(tree_height)
    left(90)
end_fill()

# draw Tree Leaves
penup()
goto(-90,tree_height)
color("green")
begin_fill()
for _ in range(3):
    forward(100)
    left(120)
end_fill()

#draw shed base
penup()
goto(50,0)
color("yellow")
begin_fill()
for _ in range(2):
    forward(200)
    left(90)
    forward(100)
    left(90)
end_fill()

#draw shed roof
penup()
goto(50,100)
color("red")
begin_fill()
for _ in range(3):
    forward(200)
    left(120)
end_fill()

#draw shed door
penup()
goto(90,0)
color("brown") 
begin_fill()
for _ in range(2):
    forward(40)
    left(90)
    forward(60)
    left(90)
end_fill()

# draw shed window
penup()
goto(170,30)
color("lightblue")
begin_fill()
for _ in range(2):
    forward(30)
    left(90)
    forward(30)
    left(90)
end_fill()

#draw sun
if 6 < x < 19:
    penup()
    goto(-200,280)
    color("yellow")
    begin_fill()
    for _ in range(36):
        forward(50)
        left(170)
end_fill()
 
done()
