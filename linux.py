from ai import startServer
from termcolor import colored
import os
from termcolor import colored
def runLinuxCommands():
    while True:
        current_working_directory = os.getcwd()
        command = input(colored(f"{current_working_directory} >>> ", "green"))
        if command == "exit":
            return
        
        if command == "ai":
            startServer()
            continue
        
        # handle cd commands inside BearCLI linux mode
        if command.startswith("cd"):
            parts = command.split(maxsplit=1)
            # plain "cd" -> go to home directory
            if len(parts) == 1 or parts[1].strip() == "":
                os.chdir(os.path.expanduser("~"))
                continue
            target = parts[1].strip()
            if target == "..":
                os.chdir("..")
                continue
            if target in ("~", "-"):
                os.chdir(os.path.expanduser("~"))
                continue
            try:
                os.chdir(target)
            except FileNotFoundError:
                print(colored(f"No such directory: {target}", "red"))
            except NotADirectoryError:
                print(colored(f"Not a directory: {target}", "red"))
            except PermissionError:
                print(colored(f"Permission denied: {target}", "red"))
            continue

        output = os.system(command)