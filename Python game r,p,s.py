# Game Rock Paper Scissors 🪨📄✂️
Tohle je můj projekt "Game Rock Paper Scissors",je to jednoduchá hra v jazyce Python kde hráč hraje proti počítači.
V kódu využívám vestavěný modul random pro náhodný výběr tahu počítače ze seznamu.
Od uživatele získávám vstup pomocí funkce input a ošetřuji ho metodou lower.
Celá herní logika a vyhodnocení vítěze, prohry nebo remízy na podmínkách if, elif, else , tahy se porovnávají pomocí
operátorů and a or, a výsledek vypisuje uživateli pomocí funkcí print


import random
choices = ["rock", "paper", "scissors"]
player = input("Choose rock, paper, or scissors: ").lower()
computer = random.choice(choices)
print("You chose:", player)
print("Computer chose:", computer)
if player == computer:
    print("It's a tie!")
elif (
    (player == "rock" and computer == "scissors")
    or (player == "paper" and computer == "rock")
    or (player == "scissors" and computer == "paper")):
    print("You win!")
else:
    print("The computer wins!")
