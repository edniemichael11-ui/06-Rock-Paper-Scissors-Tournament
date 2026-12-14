import time


class Player:
    def __init__(self, name, plays: list):
        self.name = name
        self.series_wins = 0
        self.series_losses = 0
        self.series_ties = 0
        self.round_wins = 0
        self.round_losses = 0
        self.round_ties = 0
        self.plays = plays

    def get_play(self, opponent: "Player"):
        ties = 0
        wins = 0
        losses = 0
        print("\n")
        for i in range(5):
            p1 = self.plays[i]
            p2 = opponent.plays[i]

            if p1 == p2:
                print(f"{self.name}({p1}) VS {opponent.name}({p2}): Tie")
                self.round_ties += 1
                opponent.round_ties += 1
                ties += 1
                time.sleep(0.25)
            elif (p1 == "r" and p2 == "s") or (p1 == "p" and p2 == "r") or (p1 == "s" and p2 == "p"):
                print(f"{self.name}({p1}) VS {opponent.name}({p2}): {self.name} Wins!")
                self.round_wins += 1
                opponent.round_losses += 1
                wins += 1
                time.sleep(0.25)
            else:
                print(f"{self.name}({p1}) VS {opponent.name}({p2}): {opponent.name} Wins!")
                self.round_losses += 1
                opponent.round_wins += 1
                losses += 1
                time.sleep(0.25)

        print(f"Series Results: {wins}-{losses}-{ties}")
        if wins > losses:
            print(f"{self.name} Wins!  | {opponent.name} Loses")
            self.series_wins += 1
            opponent.series_losses += 1
        elif wins == losses:
            print(f"{self.name} and {opponent.name} Tie")
            self.series_ties += 1
            opponent.series_ties += 1
        else:
            print(f"{opponent.name} Wins!  | {self.name} Loses")
            self.series_losses += 1
            opponent.series_wins += 1

    def __str__(self):
        return self.name
