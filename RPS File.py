import random
wins = 0
loses = 0
ties = 0
while True:
    choice_selected : bool = False
    while choice_selected != True:
        player_choice : str = input("Rock, Paper, or Scissors?").capitalize().strip()
        if "Rock" in player_choice:
            player_choice : str = "Rock"
            counters : list = ["Rock", "Paper", "Scissors"]
            choice_selected = True
        elif "Scissors" in player_choice:
            player_choice : str = "Scissors"
            counters : list = ["Scissors", "Rock", "Paper"]
            choice_selected = True
        elif "Paper" in player_choice:
            player_choice : str = "Paper"
            counters : list = ["Paper", "Scissors", "Rock"]
            choice_selected = True
        else:
            continue

    print(player_choice)

    outcome : float = random.random()

    if outcome < 0.33:
        print("Computer chose " + counters[0])
        print("It's a tie!")
        ties += 1
    elif outcome < 0.66:
        print("Computer chose " + counters[1])
        print("You lose!")
        loses += 1
    else:
        print("Computer chose " + counters[2])
        print("You win!")
        wins += 1

    print(f"Wins: {wins} | Loses: {loses} | Ties: {ties} | Winrate = {wins/(wins+loses+(ties/2))*100:.2f}%")




