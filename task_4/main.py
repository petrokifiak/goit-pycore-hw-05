from constants import Command
from config import MESSAGES
from utils import parse_input
from handlers import execute_command

#Hello I did a bit more :) 
#Please don’t be angry because of the additional changes, as I really wanted to move out static string, use enum and separate logic between files
# added two additional files: task_4\messages.json, task_4\constants.py
# added .env to be clickable Command.HELLO using ctrl + click
# and as you can see I splitted code between classes, do not have all logic in one file: task_4\main.py
# I have huge experience in c# but not in python if naming of file/funciton/variables are incorrect or functionality in wrong file, please write, I am always open to improvement.

def main() -> None:
    contacts = {}
    print(MESSAGES["welcome"])

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in [Command.CLOSE.value, Command.EXIT.value]:
            print(MESSAGES["goodbye"])
            break
        elif command == "":
            continue
        
        result = execute_command(command, args, contacts)
        print(result)

if __name__ == "__main__":
    main()