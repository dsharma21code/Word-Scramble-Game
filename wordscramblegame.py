import random
import time
from IPython.display import clear_output


#README
  #Directions: The game follows the following sequence:
    #Select difficulty (this will determine the length of your words and how many points you can earn)
    #Try to unscramble a random scrambled word
    #If you're wrong, you get to have a hint (up to two per round)
      #Some hints cost points, others don't
      #You can't pick the same hint twice in the same round because that would be a waste of hints and points
    #You also get points deducted per wrong guess
    #If you guess correctly in 3 or less guesses, you get points depending on your hints and number of guesses
    #There are 3 rounds
    #After the game ends, you get a statistics display with your total and average seconds and points

#CONTRIBUTIONS
  #GRACE BIAN: Developed hint system and function, handled edge cases for hint system
  #DYLAN SHARMA: Developed guessing system and system to check whether guesses were valid
  #AUSTIN YU: Developed wordbank, scrambling system, clear output, round system and statistics menu


#KNOWN ISSUES/LIMITATIONS:
  #GUI is ugly
  #Game gets boring and repetitive after the third time you play it

#FURTHER ENHANCEMENT IDEAS
  #Add additional words to wordbank
  #Add more hints
  #Improve GUI

#AUTHOR: AUSTIN YU
#---------------------
#WORDBANK
#---------------------
word_database = {
    "Animals": {
        "easy": [
            "tiger", "zebra", "otter", "donkey", "eagle", "hound", "snake", "moose", "whale", "shark"
        ],
        "medium": [
            "elephant", "dolphin", "coyote", "panther", "beaver", "falcon", "monkey", "vulture"
        ],
        "hard": [
            "alligator", "chimpanzee", "cockroach", "grasshopper", "woodpecker"
        ]
    },
    "Food": {
        "easy": [
            "tofu", "plums", "melon", "apple", "grape", "lemon", "mango", "bread", "cheese"
        ],
        "medium": [
            "banana", "avocado", "chicken", "pancake", "spinach", "lettuce", "pumpkin", "garlic"
        ],
        "hard": [
            "kiwifruit", "blueberry", "cantaloupe", "blackberry", "raspberry"
        ]
    },
    "Countries": {
        "easy": [
            "oman", "nepal", "spain", "italy", "china", "egypt", "chile", "qatar"
        ],
        "medium": [
            "brazil", "canada", "germany", "iceland", "jordan", "kenya", "uganda", "vietnam"
        ],
        "hard": [
            "guatemala", "dominican", "kazakhstan"
        ]
    },
    "Science": {
        "easy": [
            "atom", "zinc", "oxide", "energy", "neuron", "virus"
        ],
        "medium": [
            "molecule", "gravity", "protein", "enzyme", "isotope", "vector",
            "photon", "plasma", "genome", "fusion", "nucleus"
        ],
        "hard": [
            "plutonium", "radioactive", "photosynthesis", "biochemistry", "electrons"
        ]
    },
    "Technology": {
        "easy": [
            "debug", "backup", "robot", "mouse", "input", "login"
        ],
        "medium": [
            "software", "internet", "database", "keyboard", "monitor",
            "network", "encrypt", "bitcoin", "compiler", "website"
        ],
        "hard": [
            "algorithm", "firewall", "protocol", "microchip", "mainframe", "smartphone", "virtualbox"
        ]
    }
}

total_points = 0
round_count = 3 #3 rounds per game. Can change

#AUTHOR: GRACE BIAN
#---------------------
#hint_prompt function for handling hints
#---------------------
def hint_prompt(points, previousChoice = -1):

  """
      Prompts the user if they want a hint. Checks to make sure they give a valid response. If user wants hint, prompt user to pick what type of hint they want
      selectable through numbers. Checks to make sure they give a valid number and if they have already picked that hint. Subtracts 1 point if user in that round
      reveals a character. Returns new maximum number of points available for current round, and returns the choice selected.

      Args:
        points (integer): Number of points available in current round
        previousChoice (integer): Checks if there is a previous hint chosen in current round. If yes, check which hint was previously

      Returns:
        points (integer): Number of points available after hint selection
        choice (integer): The hint number selected
  """


  want_hint = input("Would you like a hint?(yes/no): ").lower()

  while want_hint != "yes" and want_hint != "no": #only possible choices are yes/no
    want_hint = input("Please select a valid choice (yes/no): ").lower()

  if want_hint == "yes": #if user wants hint
    print("Which hint would you like to use?")
    print()
    print("1. Reveal first letter(-1 point)")
    print("2. Reveal last letter(-1 point)")
    print("3. Show word length")
    print("4. Display category hint")
    print()

    hint_choice_input = input("What hint do you want (1, 2, 3, or 4)? ")

    while (hint_choice_input.isdigit() == False) or (int(hint_choice_input) not in [1, 2, 3, 4]) or (int(hint_choice_input) == previousChoice):
      if hint_choice_input.isdigit() == False: #if input is not a number
        hint_choice_input = input("Please choose a number (1, 2, 3, or 4): ")

      elif int(hint_choice_input) not in [1, 2, 3, 4]: #if input is not a valid hint number
        hint_choice_input = input("Please choose a valid hint number (1, 2, 3, or 4): ")

      elif int(hint_choice_input) == previousChoice: #if user already picked that hint in the same round
        hint_choice_input = input("Please pick a hint you haven\'t selected: ")



    if int(hint_choice_input) == 1: #display first letter
      print("The first letter is", random_word[0])
      points -= 1
    elif int(hint_choice_input) == 2: #display last letter
      print("The last letter is", random_word[-1])
      points -= 1
    elif int(hint_choice_input) == 3: #display word length
      print(f'The word is {len(random_word)} letters long')
    elif int(hint_choice_input) == 4: #display word category
      print(f'The category is {category}')
    else: #invalid
      print("Invalid choice.")
    print(f'Points remaining for this round: {points}')
    print()

    return points, int(hint_choice_input)
  else: #if user does not want hint
    return points, None

  print()
  print()


#---------------------
#INITIALIZE
#---------------------

print("Start game")
print("""
How to play:

In this game, you will be given a scrambled word belonging to one of 5 categories: animals, food, countries, science, and technology. There are three
difficulties: easy, medium, and hard.

You get to pick your difficulty at the start of the game. A harder difficulty gives more points but also longer and
harder words. Your task is to unscramble it by typing what you think the unscrambled word is.

You get three attempts. If you get the word wrong, you will
be given an option of a hint. Some hints reduce your points, while others don\'t. You can also choose not to take a hint. Pick your hint by typing each
hint\'s correspinding number.

There are three rounds to each game. Your stats will be displayed at the end.
""")

print()
difficulty = input("What difficulty do you want? (easy/medium/hard) ").lower()

#check if difficulty is valid
while difficulty != "easy" and difficulty != "medium" and difficulty != "hard":
  difficulty = input("Please pick a valid difficulty (easy/medium/hard): ").lower()
print()

clear_output()
print("START GAME")
print("UNSCRAMBLE THESE WORDS!")
print()




start_time = time.perf_counter()


chosen_words = [] #list of words already chosen

#---------------------
#START GAME
#---------------------
for n in range(round_count): #3 rounds

  clear_output()
  time.sleep(0.1) #without the time.sleep(), the clear_output() somehow affects the input on line 276. I'm not sure how adding time.sleep() helps, but my guess it that
                  #time.sleep() allows for a delay before running the rest of the code, meaning the the following outputs won't be cleared by clear_output()

  choice = 0

  #AUTHOR: AUSTIN YU
  print("------- Round", n+1, "-------")

  #get category
  category_index = random.randint(0,4)

  if category_index == 0:
    category = "Animals"
  elif category_index == 1:
    category = "Food"
  elif category_index == 2:
    category = "Countries"
  elif category_index == 3:
    category = "Science"
  else:
    category = "Technology"

  #points
  points = 0


  #get random word, and add points for difficulty

  if difficulty == "easy":
    random_word = word_database[category]["easy"][random.randint(0, len(word_database[category]["easy"]) - 1)]
    word_database[category]["easy"].remove(str(random_word)) #prevents duplicate words from happening in subsequent rounds
    points = points + 5 #base 5 points for medium words
  elif difficulty == "medium":
    random_word = word_database[category]["medium"][random.randint(0, len(word_database[category]["medium"]) - 1)]
    word_database[category]["medium"].remove(str(random_word)) #prevents duplicate words from happening in subsequent rounds
    points = points + 8 #base 8 points for medium words
  else:
    random_word = word_database[category]["hard"][random.randint(0, len(word_database[category]["hard"]) - 1)]
    word_database[category]["hard"].remove(str(random_word)) #prevents duplicate words from happening in subsequent rounds
    points = points + 10 #base 10 points for hard words


  #convert random word to list of characters
  char_list = []
  for char in random_word:
    char_list.append(char)


  #randomize the list to scramble word
  random_list = []
  char_list_copy = char_list.copy()

  for char in random_word:
    random_char = char_list_copy.pop(random.randint(0, len(char_list_copy) - 1))
    random_list.append(random_char)


  #check if word is fully scrambled
  while char_list == random_list: #if not, try again
    char_list_copy = char_list.copy()
    for char in random_word:
      random_char = char_list_copy.pop(random.randint(0, len(char_list_copy) - 1))
      random_list.append(random_char)

  print(random_list)
  print()

  #AUTHOR: DYLAN SHARMA
  #first guess
  player_guess = input("First guess: ").lower()
  print()

  #check if valid input
  while player_guess.isalpha() == False:
    player_guess = input("Invalid input. Only words are allowed: ").lower()

  count = 1

  if player_guess != random_word: #if first guess is wrong then
    print("Oh no! You got it wrong!")
    points, choice = hint_prompt(points) #call hint menu

    print()
    player_guess_new = input("Second guess: ").lower()
    print()

    count = 2

    while player_guess_new.isalpha() == False: #make sure the input is only letters
      player_guess_new = input("Invalid input. Only words are allowed: ").lower()


    if player_guess_new != random_word: #if second guess is wrong then
      print("Oh no! You got it wrong!")
      points, choice = hint_prompt(points, choice) #call hint menu


      player_guess_new2 = input("Third guess: ").lower()
      print()
      count = 3

      while player_guess_new2.isalpha() == False: #make sure the guess is only letters
        player_guess_new2 = input("Invalid input. Only words are allowed: ").lower()
        print()

      if player_guess_new2 != random_word: #if third and final guess is wrong
        print ("Fail!")
        print ('The answer was:', random_word)
        print ("0 points earned")
        points = 0 #no points for wrong answer
        print()
      else: #if third guess is right
        points -= 2 #2 point penalty for guessing wrong twice
        print ("Success!")
        print (points, "points earned")
        print()
    else: #if second guess is right
      points -= 1 #1 point penalty for guessing wrong once
      print ("Success!")
      print (points, "points earned")
      print()
  else: #if first guess is right
    print ("Success!")
    print (points, "points earned")
    print()

  if count == 1: #if only one guess needed
    print ("You took 1 guess")
  else: #if more than one guess needed
    print (f"You took {count} guesses")

  pause_input = input("Please type something when you\'re ready to end this round: ") #once user enters an input, clear output

  total_points += points #add number of points earned this round to total points earned in game

end_time = time.perf_counter()

clear_output()

#AUTHOR: AUSTIN YU
print("------GAME OVER------")
print()
print("Stats:")
print("Total points:", total_points)
print("Average points per round:", round(total_points/round_count, 2))
print("Total time taken (s):", round(end_time - start_time, 2))
print("Average time taken per round (s):", round((end_time - start_time)/round_count, 2))
