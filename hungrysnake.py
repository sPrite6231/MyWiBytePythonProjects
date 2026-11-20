import turtle 
import random
import time

t = turtle.Turtle()
t.shape('square')
t.color('brown')

def down():
    if t.heading() != 90.0:
        t.setheading(-90.0)
def right():
    if t.heading() != 180.0:
        t.setheading(0.0)
def left():
    if t.heading() != 0.0:
        t.setheading(180.0)
def up():
    if t.heading() != -90.0:
        t.setheading(90.0)

ts = t.screen
ts.bgcolor("khaki")

ts.onkey(right, "Right")
ts.onkey(left, "Left")
ts.onkey(up, "Up")
ts.onkey(down, "Down")
ts.listen()

report = turtle.Turtle()
report.penup()
report.goto(0, 0)
report.color("black")
report.ht()

n_foods = 10
list_of_foods = []
for _ in range(n_foods):
    food = turtle.Turtle()
    food.penup()
    food.speed(0)
    food.shape("square")
    food.color("blue")
    food.goto(random.randint(-200, 200), random.randint(-200, 200))
    list_of_foods.append(food)

pen = turtle.Turtle()
pen.penup()
pen.goto(180, 180)
pen.color("black")
pen.ht()

caught = [False]*n_foods

game_over = False
x_pos = []
segments = []
y_pos = []

turtle.tracer(0)

steps = 0
def move():
     global steps
     t.forward(10)
     steps = steps + 1

while game_over == False:
    ts.update()
    pen.write(len(segments), align='center', font=("Times New Roman", 24, "normal"))

   #Head position 
    x_pos.insert(0, t.xcor())
    y_pos.insert(0, t.ycor())
    
    for kk in range(n_foods):
        if not caught [kk]:
            if t.distance(list_of_foods[kk])<20 and caught[kk]==0:
                          caught[kk] = 1
                          list_of_foods[kk].color('green')
                          segments.append(list_of_foods[kk])
                          pen.clear()
    for index in range(len(segments)-1, 0, -1):
         x = segments[index-1].xcor() 
         y = segments[index-1].ycor()
         segments[index].goto(x, y)

    t.forward(20)
    steps+=1
    time.sleep(0.1)

    if len(segments) > 0:
         x=t.xcor()
         y=t.ycor()
         segments[0].st()
         segments[0].goto(x, y)

    if len(segments)==n_foods:
         if abs(t.xcor()) < 20 and abs(t.ycor()) < 20:
              game_over = True
              time.sleep(1)
              t.clear()
              t.ht()
              for kk in range(len(segments)):
                   segments[kk].ht()
              pen.clear
              report.write("Steps Taken: " + str(steps), align="center", font = ("Times New Roman", 24, "normal"))
              

turtle.done()
