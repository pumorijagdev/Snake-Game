from turtle import Turtle

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        # reading high score from text file
        with open("Projects/SnakeGame/data.txt",mode='r') as h_score:
            self.highScore = int(h_score.read())

        self.color("white")
        self.penup()
        self.goto(0,250)
        self.update_scoreboard()
        self.hideturtle()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.highScore}", align="center", font=("Arial",24,"normal"))

    # reset the scoreboard whenever score > highScore
    def reset(self):
        if self.score > self.highScore:
            self.highScore = self.score
            # write high score to file 
            with open("Projects/SnakeGame/data.txt",mode='w') as h_score:
                h_score.write(f"{self.highScore}")
        self.score = 0
        self.update_scoreboard()
    
    def increase_score(self):
        self.score+=1
        self.update_scoreboard()