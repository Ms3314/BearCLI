# we need to create a Cli tool 
import os
from termcolor import colored
from app.ai import startServer
from app.linux import runLinuxCommands

def printBear():
    print("""


         ███████████                                 █████████  █████       █████   
        ▒▒███▒▒▒▒▒███                               ███▒▒▒▒▒███▒▒███       ▒▒███    
        ▒███    ▒███  ██████   ██████   ████████  ███     ▒▒▒  ▒███        ▒███    
        ▒██████████  ███▒▒███ ▒▒▒▒▒███ ▒▒███▒▒███▒███          ▒███        ▒███    
        ▒███▒▒▒▒▒███▒███████   ███████  ▒███ ▒▒▒ ▒███          ▒███        ▒███    
        ▒███    ▒███▒███▒▒▒   ███▒▒███  ▒███     ▒▒███     ███ ▒███      █ ▒███    
        ███████████ ▒▒██████ ▒▒████████ █████     ▒▒█████████  ███████████ █████   
        ▒▒▒▒▒▒▒▒▒▒▒   ▒▒▒▒▒▒   ▒▒▒▒▒▒▒▒ ▒▒▒▒▒       ▒▒▒▒▒▒▒▒▒  ▒▒▒▒▒▒▒▒▒▒▒ ▒▒▒▒▒    
                                                                                                                                                                         
    """)
    

    print("Welcome to BearCLI , your AI coding assistant")
    print("\n")
    while True:
        print(colored("Choose one of the following modes :\n" , "yellow"))
        print(colored("linux : you will be able to run linux commands in this mode \n" , "green"))
        print(colored("ai : you will be able to chat with the ai and get help with your code \n " , "green"))
        print(colored("exit : to exit the program \n" , "green"))
        command = input(colored("(BearCLI linux/ai/exit/help)>>> ", "yellow")).strip()
        if command == "exit":
            break
        if command == "linux":
            runLinuxCommands()            
            continue
        if command == "ai":
            startServer()
            continue
        if command == "help":
            print(colored("we have the following modes :\n" , "yellow"))
            print(colored("linux : you will be able to run linux commands in this mode \n" , "blue"))
            print(colored("ai : you will be able to chat with the ai and get help with your code \n " , "blue"))
            print(colored("exit : to exit the program \n" , "blue"))
            continue
        else :
            print(colored("Invalid command" , "red"))
            continue

printBear()                                                                                                                                                                                  