###
# Draws each of the figures (square, triangle, rectangle) twice,
# in different locations
#
import figures2
import turtle

# Set up the screen
window = turtle.Screen()
window.bgcolor("lightgreen")

# Create the turtle
pen = figures2.pen
pen.speed(5)

## Draw figures
# 1. Kwadrat - pierwsze miejsce
figures2.draw_square(80)

# 2. Kwadrat - drugie miejsce
pen.penup()
pen.goto(-200, 150)
pen.pendown()
figures2.draw_square(60)

# 3. Trójkąt - pierwsze miejsce
pen.penup()
pen.goto(100, 150)
pen.pendown()
figures2.draw_trangle(80)

# 4. Trójkąt - drugie miejsce
pen.penup()
pen.goto(-200, -150)
pen.pendown()
figures2.draw_trangle(60)

# 5. Prostokąt - pierwsze miejsce
pen.penup()
pen.goto(100, -100)
pen.pendown()
figures2.draw_rectangle(120, 60)

# 6. Prostokąt - drugie miejsce
pen.penup()
pen.goto(-50, -220)
pen.pendown()
figures2.draw_rectangle(90, 45)


# Hide the turtle and finish
pen.hideturtle()
window.mainloop()