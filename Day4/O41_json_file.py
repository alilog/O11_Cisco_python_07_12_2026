'''
JSON file handling using custom context manager.

A custom context manager can be created using a class with __enter__ and __exit__ methods to safely handle JSON files.
''' 
import json

players_dict = {
    "player1": {"name": "Alice", "score": 100},
    "player2": {"name": "Bob", "score": 150},
    "player3": {"name": "Charlie", "score": 200}
}

# step 1 store the players_dict into a JSON file
with open("players.json", "w", encoding="utf-8") as f:
    json.dump(players_dict, f, indent=4)

# step 2 read the players_dict from the JSON file
with open("players.json", "r", encoding="utf-8") as f:
    loaded_players_dict = json.load(f)
    print(loaded_players_dict)  

print("=" * 60)
# step 3 update a player's score and save it back to the JSON file
loaded_players_dict["player1"]["score"] = 120
with open("players.json", "w", encoding="utf-8") as f:
    json.dump(loaded_players_dict, f, indent=4)

# step 4 read the updated players_dict from the JSON file
with open("players.json", "r", encoding="utf-8") as f:
    updated_players_dict = json.load(f)
    print(updated_players_dict)
print("=" * 60)

# step 5 append set of players
new_players = {
    "player4": {"name": "David", "score": 180},
    "player5": {"name": "Eve", "score": 220}
}

with open("players.json", "r", encoding="utf-8") as f:
    players_data = json.load(f)

players_data.update(new_players)

with open("players.json", "w", encoding="utf-8") as f:
    json.dump(players_data, f, indent=4)    

# step 6 read the final players_dict from the JSON file
with open("players.json", "r", encoding="utf-8") as f:
    final_players_dict = json.load(f)
    print(final_players_dict)
print("=" * 60)

# step 7 delete a player from the JSON file
with open("players.json", "r", encoding="utf-8") as f:
    players_data = json.load(f)

del players_data["player2"]

with open("players.json", "w", encoding="utf-8") as f:
    json.dump(players_data, f, indent=4)

# step 8 read the players_dict after deletion from the JSON file
with open("players.json", "r", encoding="utf-8") as f:
    final_players_dict = json.load(f)
    print(final_players_dict)
print("=" * 60) 