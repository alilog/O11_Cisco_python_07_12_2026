'''
1 ) create a list of tuples with cricketers detail like (name, fifties, hundreds , runs)
1.1) Extract the names of all cricketers
2 ) Extract the runs of all cricketers
3 ) Get cricketers with more than 50 fifties
4 ) Runs of cricketers with more than 50 fifties 
5 ) Runs of cricketers with more than 10000 runs
'''

# headings :
# name, fifties, hundreds, runs
cricketers = [
    ("Sachin Tendulkar", 68, 51, 18426),
    ("Ricky Ponting", 62, 30, 13704),
    ("Jacques Kallis", 58, 45, 11579),
    ("Brian Lara", 53, 34, 10405),
    ("Kumar Sangakkara", 52, 38, 14234),
    ("AB de Villiers", 46, 25, 9577),
    ("Virat Kohli", 43, 27, 12040)
]

# shortcut of using map function : list comprehension
cricketer_names = [player[0] for player in cricketers] # equivalent to using map(lambda player: player[0], cricketers)
print(cricketer_names)

cricketer_runs = [player[3] for player in cricketers] # equivalent to using map(lambda player: player[3], cricketers)
print(cricketer_runs)

# Get cricketers with more than 50 fifties
cricketers_50_fifties = [player for player in cricketers if player[1] > 50] # equivalent to using filter(lambda player: player[1] > 50, cricketers)
print(cricketers_50_fifties)

# Get cricketers with more than 50 fifties
cricketers_50_fifties_new = [(player[0],player[1]) for player in cricketers if player[1] > 50] # equivalent to using map(lambda player: (player[0], player[1]), filter(lambda player: player[1] > 50, cricketers))
print(cricketers_50_fifties_new)