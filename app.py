import random
import turtle

WIDTH = 600
HEIGHT = 600
CELL_SIZE = 20
DELAY = 0.11


class SnakeGame:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.title("Snake Game")
        self.screen.bgcolor("#121212")
        self.screen.setup(width=WIDTH, height=HEIGHT)
        self.screen.tracer(0)

        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.penup()

        self.scoreboard = turtle.Turtle()
        self.scoreboard.hideturtle()
        self.scoreboard.penup()
        self.scoreboard.color("#FFFFFF")
        self.scoreboard.goto(0, HEIGHT // 2 - 40)

        self.high_score = 0
        self.reset_state()
        self.bind_controls()

    def reset_state(self):
        self.snake = [(0, 0), (-CELL_SIZE, 0), (-2 * CELL_SIZE, 0)]
        self.direction = (CELL_SIZE, 0)
        self.next_direction = (CELL_SIZE, 0)
        self.score = 0
        self.game_over = False
        self.food = self.spawn_food()
        self.update_scoreboard()

    def bind_controls(self):
        self.screen.listen()
        self.screen.onkey(lambda: self.set_direction(0, CELL_SIZE), "Up")
        self.screen.onkey(lambda: self.set_direction(0, -CELL_SIZE), "Down")
        self.screen.onkey(lambda: self.set_direction(-CELL_SIZE, 0), "Left")
        self.screen.onkey(lambda: self.set_direction(CELL_SIZE, 0), "Right")

        self.screen.onkey(lambda: self.set_direction(0, CELL_SIZE), "w")
        self.screen.onkey(lambda: self.set_direction(0, -CELL_SIZE), "s")
        self.screen.onkey(lambda: self.set_direction(-CELL_SIZE, 0), "a")
        self.screen.onkey(lambda: self.set_direction(CELL_SIZE, 0), "d")

        self.screen.onkey(self.restart, "r")

    def set_direction(self, dx, dy):
        # Prevent 180-degree reversal into the neck
        if (dx, dy) != (-self.direction[0], -self.direction[1]):
            self.next_direction = (dx, dy)

    def spawn_food(self):
        max_x = (WIDTH // 2) - CELL_SIZE
        max_y = (HEIGHT // 2) - CELL_SIZE - 40
        occupied = set(self.snake)
        while True:
            x = random.randint(-max_x // CELL_SIZE, max_x // CELL_SIZE) * CELL_SIZE
            y = random.randint(-max_y // CELL_SIZE, max_y // CELL_SIZE) * CELL_SIZE
            if (x, y) not in occupied:
                return (x, y)

    def update_scoreboard(self):
        self.scoreboard.clear()
        self.scoreboard.write(
            f"Score: {self.score}   High Score: {self.high_score}",
            align="center",
            font=("Consolas", 16, "bold"),
        )

    def draw_cell(self, x, y, color):
        half = CELL_SIZE // 2 - 1
        self.pen.goto(x - half, y - half)
        self.pen.fillcolor(color)
        self.pen.begin_fill()
        for _ in range(4):
            self.pen.forward(half * 2)
            self.pen.left(90)
        self.pen.end_fill()

    def render(self):
        self.pen.clear()
        self.draw_cell(self.food[0], self.food[1], "#FF4D4D")
        for idx, (x, y) in enumerate(self.snake):
            color = "#4ADE80" if idx == 0 else "#22C55E"
            self.draw_cell(x, y, color)

        if self.game_over:
            self.pen.color("#FFFFFF")
            self.pen.goto(0, 15)
            self.pen.write("GAME OVER", align="center", font=("Consolas", 28, "bold"))
            self.pen.goto(0, -20)
            self.pen.write("Press R to restart", align="center", font=("Consolas", 14, "normal"))

        self.screen.update()

    def step(self):
        if self.game_over:
            return

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])

        wall_x = WIDTH // 2
        wall_y = HEIGHT // 2 - 20
        hit_wall = abs(new_head[0]) >= wall_x or abs(new_head[1]) >= wall_y
        hit_self = new_head in self.snake[:-1]

        if hit_wall or hit_self:
            self.game_over = True
            return

        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 10
            if self.score > self.high_score:
                self.high_score = self.score
            self.update_scoreboard()
            self.food = self.spawn_food()
        else:
            self.snake.pop()

    def restart(self):
        if self.game_over:
            self.reset_state()

    def run(self):
        import time

        while True:
            self.step()
            self.render()
            time.sleep(DELAY)


if __name__ == "__main__":
    SnakeGame().run()