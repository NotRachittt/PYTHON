# simple game that updates hi_score.txt if new score beats high score
import random

def game():
    print("Playing the game...")
    score = random.randint(1, 100)
    print(f"Your score: {score}")

    try:
        with open("hi_score.txt") as f:
            hiscore = f.read()
            hiscore = int(hiscore) if hiscore != "" else 0
    except FileNotFoundError:
        hiscore = 0

    if score > hiscore:
        with open("hi_score.txt", "w") as f:
            f.write(str(score))
        print("New High Score!")

game()
