import csv
from Player_class import Player


def get_players():
    valid_moves = ["r", "s", "p"]
    players = []
    with open("player.csv", "r") as file:
        player_info = csv.reader(file)
        for row in player_info:
            if len(row) < 6:
                continue
            name = row[0].strip()
            plays = [play.strip().lower() for play in row[1:6]]
            if any(play not in valid_moves for play in plays):
                continue
            players.append(init_player(name, plays))
        return players
    


def init_player(name, plays):
    return Player(name, plays)




def display_results(players):
    print("\n")
    print("=================================================")
    print("                 TOURNAMENT RESULTS")
    print("=================================================")
    if not players:
        print("No players participated.")
        return

    total_series = 0
    total_matches = 0
    for player in players:
        total_series += player.series_wins + player.series_losses + player.series_ties
        total_matches += player.round_wins + player.round_losses + player.round_ties
    print(f"\nSeries Played: {total_series // 2}")
    print(f"Total Matches Played: {total_matches // 2}")

    standings = _get_standings(players)
    _display_standings(standings)
    _display_champions(_get_champions(players))


def _get_standings(players):
    return sorted(
        players,
        key=lambda player: (
            -player.series_wins,
            -player.round_wins,
            player.round_losses,
            player.name.lower(),
        ),
    )


def _display_standings(standings):
    print("\n")
    print("-------------------------------------------------")
    print(f"{'Player':<12} {'SW':>5} {'SL':>5} {'ST':>5} {'RW':>5} {'RL':>5} {'RT':>5}")
    print("-------------------------------------------------")
    for player in standings:
        print(
            f"{player.name:<12} {player.series_wins:>5} "
            f"{player.series_losses:>5} {player.series_ties:>5} "
            f"{player.round_wins:>5} {player.round_losses:>5} "
            f"{player.round_ties:>5}"
        )
    print("-------------------------------------------------")


def _get_champions(players):
    best_rank = max(
        (player.series_wins, player.round_wins, -player.round_losses)
        for player in players
    )
    return [
        player
        for player in players
        if (player.series_wins, player.round_wins, -player.round_losses) == best_rank
    ]


def _display_champions(champions):
    print("\n")
    print("=================================================")
    if len(champions) == 1:
        print(f"CHAMPION: {champions[0].name}")
    else:
        print("CO-CHAMPIONS:")
        for player in champions:
            print(f"- {player.name}")
    print("=================================================")


    