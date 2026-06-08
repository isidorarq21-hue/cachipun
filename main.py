import random
def main():
    print("Let's play cachipun. Cachipun is what we Chileans call the classic game of rock, paper, scissors. The way it is played is that rock crushes scissors, scissors cut paper, and paper covers rock. You will play against the computer; the first to win 2 games is the winner.")
    options = ['rock', 'paper', 'scissors']
    score_player = 0
    score_computer = 0
    game = 0
    print("-" * 40)
    while score_player < 2 and score_computer < 2:
        game += 1
        print(f"Game {game}")
        print(f"Scores: you -> {score_player} | computer -> {score_computer}")
        player = input("Select rock, paper or scissors: ")
        if player not in options:
            print("Invalid option. Please write rock, paper or scissors")
            game -= 1
            continue
        computer = random.choice(options)
        print(f"Computer select: {computer}")
        if player == computer:
            print("It's a draw. No one gets any points.")
        elif (player == 'rock' and computer == 'scissors') or \
        (player == 'paper' and computer == 'rock') or \
        (player == 'scissors' and computer == 'paper'):
            print("You win this game.")
            score_player += 1
        else:
            print("Computer wins this game.")
            score_computer += 1
    print("\n" + "=" * 40)
    print("End of game")
    print(f"Final score: you -> {score_player} | computer -> {score_computer}")
    print("=" * 40)
    if score_player > score_computer:
        print("Congratulations, you win.")
    else:
        print("Computer wins. Better luck next time.")


if __name__ == "__main__":
    main()