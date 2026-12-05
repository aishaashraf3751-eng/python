import turtle

screen = turtle.Screen()
screen.title("Turtle Graphics")
screen.bgcolor("lightblue")

artist = turtle.Turtle()
artist.shape("turtle")

movement_speed = 50
artist.speed(movement_speed)


draw_petal = True
while draw_petal:
    artist.circle(50, 60)
    artist.left(120)
    artist.circle(50, 60)
    artist.left(60)

    draw_petal = False

draw_flower = True
while draw_flower:
    for _ in range(6):
        artist.circle(50, 60)
        artist.left(120)
        artist.circle(50, 60)
        artist.left(60)
    draw_flower = False

draw_stem = True
while draw_stem:
    artist.right(30)
    artist.forward(500)
    draw_stem = False

turtle.penup()
turtle.goto(70, 190)
turtle.setheading(0) 
turtle.pendown()

draw_circle = True
while draw_circle:
    turtle.circle(50)
    turtle.fillcolor("yellow")
    began_fill = True
    while began_fill:
        turtle.begin_fill()
        turtle.circle(50)
        turtle.end_fill()
        began_fill = False
    draw_circle = False

    turtle.penup()
    turtle.goto(-130, 190)
    turtle.setheading(0)
    turtle.pendown()

draw_spiral = True
while draw_spiral:
    for i in range(1, 21):
        turtle.forward(i * 2)
        turtle.right(45)
    draw_spiral = False

   


