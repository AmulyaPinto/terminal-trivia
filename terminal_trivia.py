# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# TRIVIA
# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Authors note: This is a fun Trivia game that you can play with your friends and check who's leading on the leaderboard
# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Importing necessary modules
import random

# Printing how to play
print("""\nHOW TO PLAY: 
Each question along with its choice options will be presented to you, type a, b, c, or d and press \'Enter\' to submit your answer.
You can type \'quit\' at any time during the trivia to stop early and see your scores.\n""")


# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# STEP 1

# Using class as the data structure to represent Question with its objects

class Question:
    def __init__(self, prompt, choices, answer):
        self.prompt = prompt
        self.choices = choices
        self.answer = answer


# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# STEP 2

# Adding all the trivia questions into the question bank using the Question object

question_bank = [
    Question("What is the capital of Japan?", ["Seoul", "Beijing", "Tokyo", "Bangkok"], "c"),
    Question("Which planet is known as the Red Planet?", ["Venus", "Mars", "Jupiter", "Saturn"], "b"),
    Question("Who painted the Mona Lisa?", ["Vincent van Gogh", "Pablo Picasso", "Leonardo da Vinci", "Claude Monet"], "c"),
    Question("What is the largest ocean on Earth?", ["Atlantic", "Indian", "Arctic", "Pacific"], "d"),
    Question("How many continents are there?", ["5", "6", "7", "8"], "c"),
    Question("What is the chemical symbol for gold?", ["Go", "Gd", "Au", "Ag"], "c"),
    Question("Which country is home to the kangaroo?", ["South Africa", "Australia", "Brazil", "India"], "b"),
    Question("What year did World War II end?", ["1943", "1945", "1947", "1950"], "b"),
    Question("What is the smallest prime number?", ["0", "1", "2", "3"], "c"),
    Question("Which language has the most native speakers worldwide?", ["English", "Hindi", "Spanish", "Mandarin Chinese"], "d"),
    Question("What is the longest river in the world?", ["Amazon", "Nile", "Yangtze", "Mississippi"], "b"),
    Question("How many strings does a standard guitar have?", ["4", "5", "6", "7"], "c"),
    Question("What is the currency of the United Kingdom?", ["Euro", "Dollar", "Pound Sterling", "Franc"], "c"),
    Question("What gas do plants primarily absorb for photosynthesis?", ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"], "c"),
    Question("Who wrote \"Romeo and Juliet\"?", ["Charles Dickens", "William Shakespeare", "Jane Austen", "Mark Twain"], "b"),
    Question("What is the smallest country in the world?", ["Monaco", "Vatican City", "San Marino", "Liechtenstein"], "b"),
    Question("What is the hardest natural substance on Earth?", ["Gold", "Diamond", "Quartz", "Titanium"], "b"),
    Question("Who was the first President of the United States?", ["Thomas Jefferson", "George Washington", "John Adams", "Abraham Lincoln"], "b"),
    Question("Which movie won the Academy Award for Best Picture in 1994?", ["Pulp Fiction", "Forrest Gump", "The Shawshank Redemption", "The Lion King"], "b"),
    Question("How many players are on a standard football team on the field at once?", ["9", "10", "11", "12"], "c"),
    Question('Who wrote \"Pride and Prejudice\"?', ["Emily Bronte", "Jane Austen", "Virginia Woolf", "George Eliot"], "b"),
    Question("How many colours are in a rainbow?", ["5", "6", "7", "8"], "c"),
    Question("Which desert is the largest in the world?", ["Sahara", "Gobi", "Antarctic", "Kalahari"], "c"),
    Question("How many bones are in the adult human body?", ["186", "206", "226", "246"], "b"),
    Question("In which year did the Titanic sink?", ["1905", "1912", "1918", "1923"], "b"),
    Question("Who directed the movie \"Jaws\"?", ["George Lucas", "Steven Spielberg", "Martin Scorsese", "James Cameron"], "b"),
    Question("In which sport would you perform a \"slam dunk\"?", ["Volleyball", "Basketball", "Tennis", "Badminton"], "b"),
    Question("What is the first book in the Harry Potter series?", ["Chamber of Secrets", "Philosopher\'s Stone", "Goblet of Fire", "Prisoner of Azkaban"], "b"),
    Question("What is the tallest mountain in the world?", ["K2", "Mount Everest", "Kilimanjaro", "Denali"], "b"),
    Question("What is the capital of Canada?", ["Toronto", "Vancouver", "Ottawa", "Montreal"], "c"),
    Question("What gas makes up most of the Earth\'s atmosphere?", ["Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen"], "c"),
    Question("Which ancient civilisation built the pyramids of Giza?", ["Greek", "Roman", "Egyptian", "Mesopotamian"], "c"),
    Question("What is the highest-grossing film of all time?", ["Avatar", "Avengers: Endgame", "Titanic", "Star Wars"], "a"),
    Question("How often are the Summer Olympic Games held?", ["Every 2 years", "Every 3 years", "Every 4 years", "Every 5 years"], "c"),
    Question("Who wrote \"1984\"?", ["Aldous Huxley", "Ray Bradbury", "George Orwell", "H.G. Wells"], "c"),
    Question("Which instrument has 88 keys?", ["Organ", "Piano", "Accordion", "Xylophone"], "b"),
    Question("Which African country was never colonised by a European power?", ["Kenya", "Ethiopia", "Nigeria", "Ghana"], "b"),
    Question("What is the speed of light approximately?", ["300,000 km/s", "150,000 km/s", "30,000 km/s", "3,000,000 km/s"], "a"),
    Question("The Berlin Wall fell in which year?", ["1985", "1987", "1989", "1991"], "c"),
    Question("Which band released the album \"Abbey Road\"?", ["The Rolling Stones", "The Beatles", "Led Zeppelin", "Pink Floyd"], "b"),
    Question("Which country has won the most FIFA World Cups?", ["Germany", "Argentina", "Brazil", "France"], "c"),
    Question("In Greek mythology, who is the god of the sea?", ["Zeus", "Apollo", "Poseidon", "Hades"], "c"),
    Question("What is the main ingredient in guacamole?", ["Tomato", "Avocado", "Onion", "Lime"], "b"),
    Question("What is the longest wall in the world?", ["Great Wall of China", "Hadrian\'s Wall", "Berlin Wall", "Western Wall"], "a"),
    Question("Which planet has the most moons?", ["Jupiter", "Saturn", "Neptune", "Uranus"], "b"),
    Question("Who was known as the \"Maid of Orleans\"?", ["Marie Antoinette", "Joan of Arc", "Catherine the Great", "Cleopatra"], "b"),
    Question("In \"The Wizard of Oz\", what colour are Dorothy\'s slippers?", ["Silver", "Red", "Gold", "Blue"], "b"),
    Question("What is the maximum score possible in ten-pin bowling?", ["200", "250", "300", "350"], "c"),
    Question("What is the name of the fictional wizarding school in Harry Potter?", ["Durmstrang", "Beauxbatons", "Hogwarts", "Ilvermorny"], "c"),
    Question("How many sides does a hexagon have?", ["5", "6", "7", "8"], "b")
]

# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# STEP 3

# Ask one question

# Assigning letters for the respective choices in a list
letters = ["a)", "b)", "c)", "d)"]

# To show the choices
def show_choices(choices):
    for i in range(len(choices)):
        print(f"{letters[i]} {choices[i]}")


# Show the player the question, the choices using show_choices function and ask for their input and compare it to the answer of the question to return True or False based on correctness
def ask_question(question):
    print(question.prompt)

    # Figuring out the actual word (the word/string(answer) of the trivia question) using the corresponding letter in the answer section of question_bank
    alphabetic_labels = ["a", "b", "c", "d"]
    position_of_answer = alphabetic_labels.index(question.answer)  # finding the index position of the answer
    correct_word = question.choices[position_of_answer]  # assigning the word thats in that index position to variable named correct_word

    # Shuffle a Copy of the choices list (not shuffling the original choices list)
    shuffled_choices = question.choices.copy()  # assigning a copy of the original choices list to a variable named shuffled_choices
    random.shuffle(shuffled_choices)  # randomly shuffling the choices in that copied list(shuffled_choices)

    # Show the Shuffled choices list using show_choices() function
    show_choices(shuffled_choices)

    # Find where the correct word/string landed after Shuffling in the shuffled choices list and converting it back to a correponding letter so we know whether the input from player is the correct answer
    new_position = shuffled_choices.index(correct_word)  # finding the index position of the correct word(answer)
    new_correct_label = alphabetic_labels[new_position]  # assigning the index position of the correct word in shuffled choices list to variable named new_correct_letter

    # Ask player to input their choice (remove any spaces with .strip() and make sure their input is in lowercase with .lower())
    players_input = input("Enter your choice a/b/c/d here: ").strip().lower()

    # Comparing players input with the new_correct_letter to see if they got it right or not
    if players_input == "quit":
        return "quit"
    elif players_input != new_correct_label:
        print("❌ Incorrect!")  # prints this if input is wrong
        return False
    else:
        print("✅ Correct!")  # prints this if input is correct
        return True


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# STEP 4

# Show results with score, total and percentage

def show_results(score, total):
    if total == 0:
        print("\nUh oh, You didn\'t answer any of the trivia questions, so there\'s no score to show! 😞")

    else:
        percentage = (score / total) * 100
        print(f"\n🥳 Trivia done! You scored {score} out of {total} ({percentage:.1f}%).")

        if percentage >= 80:
            print("🎉 Excellent work!")
        elif percentage >= 50:
            print("👍 Not bad!")
        else:
            print("📚 Keep practising!")


# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# STEP 5

# Main quiz loop which shows the score at the end of the trivia game

def run_quiz():
    shuffled_questions = question_bank.copy()  # to prevent rearranging the original question bank list using .copy() which makes a duplicate of the list
    random.shuffle(shuffled_questions)
    score = 0
    questions_answered = 0

    for question in shuffled_questions:
        result = ask_question(question)
        if result == "quit":
            break
        questions_answered += 1
        if result:
            score += 1

    show_results(score, questions_answered)
    return score, questions_answered


# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# STEP 6

# Saving a score to a leaderboard file

def save_score(player_name, score, total):
    with open("leaderboard.txt", "a") as file:
        file.write(f"{player_name},{score},{total}\n")


# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# STEP 7

# Reading and displaying the Leaderboard

def show_leaderboard():
    try:
        with open("leaderboard.txt", "r") as file:
            entries = []
            for line in file:
                player_name, score, total = line.strip().split(",")
                entries.append((player_name, int(score), int(total)))

        entries.sort(key=lambda entry: entry[1], reverse=True)

        for player_name, score, total in entries:
            print(f"{player_name} with score {score}, and total {total}")

    except FileNotFoundError:
        print("No scores logged yet.")


# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# STEP 8

# The Main Menu

def main_menu():
    while True:
        print("\n1. Play Trivia  2. View Leaderboard  3. Exit")
        players_choice = input("Choose an option 1/2/3 and press \'Enter\': ").strip()

        if players_choice == "1":
            player_name = input("Enter your name: ").strip()
            final_score, total_answered = run_quiz()
            save_score(player_name, final_score, total_answered)
        elif players_choice == "2":
            show_leaderboard()
        elif players_choice == "3":
            print("Thanks for playing!👋")
            break
        else:
            print("Invalid option.")

main_menu()

# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
