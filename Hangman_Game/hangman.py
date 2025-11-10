# Hangman Game
import random
from manstages import stages
from pokemonList import gen1_pokemon

lives = 6
# Choosing a Random Word from the List
chosen_word = gen1_pokemon[random.randint(0,3)]
print(chosen_word)

# Asking user a letter and hiding the answer with "_"
placeholder = ""
word_length = len(chosen_word)
for letter in range(word_length):
    placeholder += '_'
print(placeholder)
# Letting the User guess again
game_over = False
correct_letters = []
while not game_over:
    #Char Input
    guess = input("Please enter a character: ").lower()
    # if user guessed a letter already
    if guess in correct_letters:
        print("You've already guessed {guess}.")

    # Checking Letter in guess and replacing '_' with the correct guess
    display = ""
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    print(display)
    # Lives Decline System
    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed {guess}. That is not in the word. Hence, you lose a life.")

        if lives == 0:
            game_over = True
            print("You Lose.")
            print(f"The Word was {chosen_word}.")

    if "_" not in display:
        game_over = True
        print("You Win.")
      
    # Stages Display
    print(stages[lives])