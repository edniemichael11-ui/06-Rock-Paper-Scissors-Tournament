import Functions as FN



def main():
    players = FN.get_players()
    for i in range(len(players)):
        for j in range(i + 1, len(players)):
            players[i].get_play(players[j])
    FN.display_results(players)


if __name__ == "__main__":
    main()
