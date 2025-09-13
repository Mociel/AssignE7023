import matplotlib.pyplot as plt
import matplotlib.patches as patches

def main():
    mode = input("-------Welcome to the Fractal pattern painter-------\n \
--------Please select the mode of the paint:--------\n \
1. Sierpinski carpet\n \
2. Koch snowflake\n \
3. Spined snowflake\n \
4. Sweep depth snowflakes\n")
    depth = int(input("Please specify the depth of the fractal elements \
 (0-4 for Sierpinski carpet, 0-7 for Koch snowflake)\n"))
    if mode in [1, "1", "Sierpinski carpet", "Sierpinski","sierpinski","carpet"]:
        sierpinski_carpet(depth)
    elif mode in [2, "2", "Koch snowflake", "Koch","koch"]:
        degree = 360
        import turtle
        screen = turtle.Screen()
        spin_snowflake(depth, degree)
        screen.exitonclick()
    elif mode in [3, "3", "Spined","spined"]:
        degree = float(input("Please specify the spin angle in degrees for snowflake\n"))
        import turtle
        screen = turtle.Screen()
        spin_snowflake(depth, degree)
        screen.exitonclick()
    elif mode in [4, "4", "Sweep depth snowflakes","Sweep","sweep","sweep depth"]:
        degree = float(input("Please specify the spin angle in degrees for snowflake\n"))
        import turtle
        screen = turtle.Screen()
        for dep in range(depth):
            spin_snowflake(dep, degree)
        screen.exitonclick()
    else:
        print("Please enter the correct name of the mode")

def carpet(ax, x, y, size, level):
    if level == 0:
        rect = patches.Rectangle((x, y), size, size, facecolor='black')
        ax.add_patch(rect)
    else:
        new_size = size / 3
        for i in range(3):
            for j in range(3):
                if i == 1 and j == 1:
                    continue
                carpet(ax, x + i * new_size, y + j * new_size, new_size, level - 1)

def sierpinski_carpet(depth):
    fig, ax = plt.subplots()
    ax.set_aspect('equal')
    ax.set_axis_off()
    
    carpet(ax, 0, 0, 1, depth)
    plt.show()

def koch_line(t, length, depth):
    if depth ==0:
        t.forward(length)
    else:
        length !=1.0
        koch_line(t, length, depth-1)
        t.left(60)
        koch_line(t, length, depth-1)
        t.right(120)
        koch_line(t, length, depth-1)
        t.left(60)
        koch_line(t, length, depth-1)

def snowflake(t, length, depth, color):
    colors = ["#7393B3","#FFFFFF","#B2BEB5"]
    t.color(colors[color % len(colors)])
    for i in range(3):
        koch_line(t, length, depth)
        t.right(120)

def spin_snowflake(depth, degree):
    import turtle
            
    screen = turtle.Screen()
    screen.setup(1000,1000)
    screen.bgcolor("black")
    screen.title("A Snowflake")

    screen.tracer(0,0) # for direct show

    koch_turtle = turtle.Turtle()
    koch_turtle.speed(0)
    koch_turtle.penup()
    koch_turtle.goto(0,0)
    koch_turtle.pendown()

    koch_turtle.hideturtle()

    for i in range(int(360/degree)):
        snowflake(koch_turtle, int(32/(2**(depth-1))), depth, i)
        koch_turtle.right(degree)
    screen.update()

if __name__ == "__main__":
    main()