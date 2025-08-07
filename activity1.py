import turtle 
turtle .Screen().bgcolor("Yellow")
turtle.Screen().setup(500,500)
polygon = turtle.Turtle() 
num_side = 3
num_length= 70
angle = 360 / num_side

for i in range(num_side):
    polygon.forward(num_length)
    polygon.right(angle)

turtle.done()

