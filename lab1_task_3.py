players = ["Маша", "Петя", "Саша", "Оля", "Кирилл", "Коля"]

player_count = len(players)
middle = player_count // 2
first_team = players[:middle]
second_team = players[middle:]

print(first_team)
print(second_team)
