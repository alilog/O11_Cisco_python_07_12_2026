'''
File handling in Python
types of files: text, binary
File handling modes:
    'r' - read
    'w' - write
    'a' - append
    'b' - binary
    'x' - create
    'r+' - read and write
    'w+' - write and read 
    'a+' - append and read
'''
'''
prompt
1. create a text file
2. add a list of players 
3. one player in each line
4. save the file
5. open the same file
6. load into the list
7. close the file

'''

players = [
    "Virat Kohli",
    "Rohit Sharma",
    "Steve Smith",
    "Kane Williamson",
]

file_name = "players.txt"

# Create the text file and save one player on each line.
with open(file_name, "w", encoding="utf-8") as file:
    file.write("\n".join(players))
    file.write("\n")

# Open the same file, load its contents into a list, and close it.
with open(file_name, "r", encoding="utf-8") as file:
    loaded_players = [line.strip() for line in file]

print(loaded_players)
