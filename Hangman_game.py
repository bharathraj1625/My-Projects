import random


stages = ['''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
      |
      |
      |
      |
=========''']

logo = '''  _                                                                 
| |                                                               
| |__  __ _ _ __  __ _ _ __ ___  __ _ _ __ 
| '_ \/ _` | '_ \/ _` | '_ ` _ \/ _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                     
                   |___/                      '''

# Word bank of animals (using the one defined in your prompt)
word_list = ('ant baboon badger bat bear beaver camel cat clam cobra cougar '
             'coyote crow deer dog donkey duck eagle ferret fox frog goat '
             'goose hawk lion lizard llama mole monkey moose mouse mule newt '
             'otter owl panda parrot pigeon python rabbit ram rat raven '
             'rhino salmon seal shark sheep skunk sloth snake spider '
             'stork swan tiger toad trout turkey turtle weasel whale wolf '
             'wombat zebra ').split()
# --- End of Data ---


# Game Setup
chosen_word = random.choice(word_list)
word_length = len(chosen_word)
end_of_game = False
# The number of lives must correspond to the number of stages (len(stages) - 1)
lives = 6 

print(logo)

# Create blanks
display = ["_"] * word_length

# Main Game Loop
while not end_of_game:
    print(f"\n{' '.join(display)}")
    # Print the current stage of the hangman
    # Since lives is the index, and we have 7 stages (0 to 6), 
    # we use lives directly: 6 (full) -> 0 (empty)
    print(stages[lives])

    guess = input("Guess a letter: ").lower()

    # Check if the player already guessed this letter
    if guess in display:
        print(f"You've already guessed **{guess}**.")

    # Check guessed letter
    found_match = False
    for position in range(word_length):
        letter = chosen_word[position]
        if letter == guess:
            display[position] = letter
            found_match = True

    # Check if the guess is wrong
    if not found_match and guess not in display:
        lives -= 1
        print(f"You guessed **{guess}**, that's not in the word. You lose a life.")

        if lives == 0:
            end_of_game = True
            print(f"\n**You lose!** The word was **{chosen_word}**.")

    # Check if the player has won
    if "_" not in display:
        end_of_game = True
        print(f"\n**You win!** The word was **{chosen_word}**.")