from turtle import Turtle, Screen
import random
import time

# Setup the screen
screen = Screen()
screen.bgcolor("white")
screen.setup(width=800, height=600)
screen.title("Car Game")
screen.tracer(0)  # Turn off automatic screen updates for performance

# Starting position and movement variables
starting_position = (0, -280)
move_distance = 20
finish_line = 280
starting_move_distance = 5

# Character class
class Character(Turtle):
    def __init__(self):
        super().__init__()
        self.color("black")
        self.shape("turtle")
        self.penup()
        self.goto(starting_position)
        self.setheading(90)

    def move(self):
        self.forward(move_distance)

    def reset(self):
        self.goto(starting_position)

    def at_finish_line(self):
        return self.ycor() > finish_line

# Car manager class
class CarManager:
    def __init__(self):
        self.all_cars = []
        self.car_speed = starting_move_distance

    def create_car(self):
        random_chance = random.randint(1, 6)
        if random_chance == 1:
            new_car = Turtle("square")
            new_car.shapesize(stretch_wid=2, stretch_len=1)
            new_car.color(random.choice(["purple", "red", "green", "blue", "black"]))
            new_car.penup()
            random_y = random.randint(-250, 250)
            new_car.goto(380, random_y)
            self.all_cars.append(new_car)

    def move_cars(self):
        for car in self.all_cars:
            car.backward(self.car_speed)

    def increase_speed(self):
        self.car_speed *= 1.1  # Increase speed by 10% instead of multiplying by 5

# Create character and car manager instances
character = Character()
car_manager = CarManager()

# Set up key binding for moving the character
screen.listen()
screen.onkey(character.move, "Up")

game_is_on = True

# Main game loop
while game_is_on:
    time.sleep(0.1)

    # Create new cars and move existing cars
    car_manager.create_car()
    car_manager.move_cars()

    # Check for collision with any car
    for car in car_manager.all_cars:
        if car.distance(character) < 20:
            game_is_on = False

    # Check if the character reached the finish line
    if character.at_finish_line():
        character.reset()  # Reset character to starting position
        car_manager.increase_speed()  # Increase speed of cars

    screen.update()  # Update the screen after each iteration

# Exit game after collision
screen.bye()
