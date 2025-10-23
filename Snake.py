from turtle import Turtle

STARTING_POSITION = [(0,0),(-20,0),(-40,0)]
MOVE_DISTANCE = 20
UP = 90
RIGHT = 0
DOWN = 270
LEFT = 180

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
    
    # create snake body
    def create_snake(self):
        for position in STARTING_POSITION:
            self.add_segment(position)
    
    # adding segment
    def add_segment(self,position):
        new_segment = Turtle(shape="square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)
    
    # extending length of snake
    def extend(self):
        self.add_segment(self.segments[-1].position())
    
    # move the snake
    def move(self):
        # move 3rd segment to 2nd segment place and so on..
        for seg_num in range(len(self.segments)-1,0,-1):
            new_x = self.segments[seg_num-1].xcor()
            new_y = self.segments[seg_num-1].ycor()
            self.segments[seg_num].goto(new_x,new_y)

        self.segments[0].forward(MOVE_DISTANCE)

    # reset --> game over
    def reset(self):
        for seg in self.segments:
            seg.goto(1000,1000)
        self.segments.clear()
        self.create_snake()
    
    #  controlling snake movement - up, down, left, right
    def up(self):
        if self.segments[0].heading != DOWN:
            self.segments[0].setheading(UP)
    
    def down(self):
        if self.segments[0].heading != UP:
            self.segments[0].setheading(DOWN)

    def left(self):
        if self.segments[0].heading != RIGHT:
            self.segments[0].setheading(LEFT)

    def right(self):
        if self.segments[0].heading != LEFT:
            self.segments[0].setheading(RIGHT)

