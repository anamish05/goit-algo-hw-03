import turtle
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Function to draw Koch curve of a given order
def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)

# Function to set up the turtle and draw the Koch curve
def draw_koch_curve(t, order, size=300):
    t.speed(0)  
    koch_curve(t, order, size)

# Function to draw a triangle with Koch curves on each side
def draw_triangle_koch(order, size=300):
    window = turtle.Screen()
    window.bgcolor("blue")

    t = turtle.Turtle()
    t.penup()
    t.goto(-size / 2, 0)
    t.pendown()
    t.speed(0)  

    for _ in range(3):
        draw_koch_curve(t,order)
        t.left(120)
  
    window.mainloop()

#testing drawing
def main():
    order=int(input("Enter the order of the Koch curve (non-negative integer): "))
    if order >0:
        draw_triangle_koch(order)
    else:
        print("Invalid input. Please enter a non-negative integer.")

if __name__ == "__main__":
    main()