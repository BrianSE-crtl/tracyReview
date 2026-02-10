import os 
from turtle import * 
os.system('cls')

setup(width = 800, height = 800)

pensize(5)
speed(0)

# head
goto(0, -100)
begin_fill()
circle(180)
color("pink")
end_fill()

# right ears
color("black")
circle(180, 135)
right(90)
begin_fill()
circle(45,210)
color("pink")
end_fill()

color("black")
forward(1)

penup()
right(90)

circle(190,50)

# left ears 

right(270)
pendown()
begin_fill()
circle(45,-210)
color("pink")
end_fill()


# nose 

penup()
goto(0,-80)
color("black")
forward(150)
pendown()
right(-80)
circle(50, 200)
right(10)
forward(50)
circle(50,180)
forward(50)

# nostrills 
left(90)
penup()
forward(25)
pendown()
forward(50)
penup()
backward(75)
left(90)
forward(50)
right(90)
forward(25)
pendown()
forward(50)
# left eye 
penup()
goto(-100,100)
pendown()
begin_fill()
circle(15)
end_fill()
left(90)
forward(3)
color("white")
begin_fill()
circle(2)
end_fill()

# right eye
color("black")
penup()
goto(100,100)
pendown()
begin_fill()
circle(15)
end_fill()
goto(86,112)
color("white")
begin_fill()
circle(2)
end_fill()

penup()
goto(0,0)

























# keeps window opened
done()






