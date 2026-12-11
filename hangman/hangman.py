import random

def play_game():
    words = ['python', 'java', 'javascript', 'php']
    word = random.choice(words)
    hidden = list("-" * len(word))
    guessed_letters = set()
    attempts = 8

    while attempts > 0 and '-' in hidden:
        print()
        print("".join(hidden))
        letter = input("Input a letter: ")
        if len(letter) != 1:
            print('You should input a single letter')
        if not (letter.isascii() and letter.islower()):
            print('Please enter a lowercase English letter')
            continue
        if letter in guessed_letters:
            print("You already guessed that letter")
            continue
        guessed_letters.add(letter)
        if letter in word:
            for i in range(len(word)):
                if word[i] == letter:
                    hidden[i] = letter
        else:
            print("That letter doesn't appear in the word")
            attempts -= 1

    if "-" not in hidden:
        print("You guessed the word "+word+'!')
        print("You survived!")
    else:
        print("You lost!")

print("HANGMAN")
while True:
    command = input('Type "play" to play the game, "exit" to quit: ')
    if command == 'play':
        play_game()
    elif command == 'exit':
        break
