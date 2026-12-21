a = "Your Score:"
b = "Score + 10"
c = "Score - 10"
v = 0.8
#score = 0
#HELP MSGs START
Help0 = "The Commands Currently Available In The Game:"
Help1 = "Type in 'GAME_VERSION' to see the current version of Grand Quiz."
Help2 = "Type in 'SETTINGS' or '&' to see your current settings. All changes are permanent."
Help3 = "Type in 'STOP' or '.' to exit the game."
Help4 = "During the game type in 'stop' or '.' to stop the quiz."
Help5 = "After the quiz ends type in 'Y' (Yes) to restart the game. Type in 'N' (No) to leave, requires secondary command to exit."
Help6  = "After you type in 'N', type in 'x' or 'exit()' to exit the game."
Help7 = "Type in 'RULES' to view the rules of the quiz."
Help8 = "Type in 'RESET_SETTINGS' or '!&' to reset your current settings back to the default settings."
Help9 = "Type in 'HIGHSCORES' or 'RECORDS' to see all of your highscores for every difficulty."
#HELP MSGs END
#RULES MSGs START
Rule1 = "Every Correct Answer Gives 10 Score"
Rule2 = "Every Incorrect Answer Takes 10 Score"
Rule3 = "You need atleast ONE (1) correct asnwer to get a New Highscore."
#RULES MSGs END

import time
import random
import json
import os

settings_file = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "settings.json"
)

def load_settings():
    default_settings = {
        "DIVIDE": ":",
        "MULTIPLY": "*",
        "SELECTION": "WORDS",
        "NEW_PLAYER": True
    }

    if os.path.exists(settings_file):
        with open(settings_file, "r", encoding="utf-8") as file:
            saved_settings = json.load(file)

        default_settings.update(saved_settings)

    return default_settings

def save_settings():
    with open(settings_file, "w", encoding="utf-8") as file:
        json.dump(settings, file, indent=4, ensure_ascii=False)

def first_time_introduction():
    if settings["NEW_PLAYER"] == True:
        print("Welcome to Grand Quiz! It looks like you're new here!")
        print()
        print("There are 15 math questions. Answer as many questions, as fast as you can, and try to beat your own records! Results will be shown at the end of the quiz.")
        while True:
            answer = input("This game has several commands, I won't be able to tell you each one. But there is a command that can! Type in 'Help' or 'Coms' to continue: ").strip().upper()

            if answer == "HELP" or answer == "COMS":
                settings["NEW_PLAYER"] = False
                save_settings()
                print("Tutorial Complete!")
                print()
                #HELP
                print(Help0)
                print(Help1)
                print(Help2)
                print(Help8)
                print(Help9)
                print(Help7)
                print(Help3)
                print(Help4)
                print(Help5)
                print(Help6)
                break
            else:
                print("Invalid! Please type 'HELP' or 'COMS'")


####################################################################


def generate_question(difficulty):
    while True:
        if difficulty == "EASY":
            num1 = random.randint(1,20)
            num2 = random.randint(1,20)
            op = random.choice(["+","-"])
        elif difficulty == "MEDIUM":
            num1 = random.randint(1,50)
            num2 = random.randint(2,12)
            op = random.choice(["+","-","*"])
        elif difficulty == "HARD":
            num1 = random.randint(10,100)
            num2 = random.randint(2,20)
            op = random.choice(["*",":"])
        #Calculating Answer   
        if op == "+":
            ans = num1 + num2
        elif op == "-":
            ans = num1 - num2
        elif op == "*":
            ans = num1 * num2
        elif op == ":":
            num1 = num1 * num2 #?
            ans = num1 // num2

        display_op = op

        if op == ":":
            display_op = settings["DIVIDE"]
        elif op == "*":
            display_op = settings["MULTIPLY"]

        if difficulty == "HARD":
            if num1 > 100 or num2 > 100:
                continue
        question_text = f"What is {num1}{display_op}{num2}? Answer:"
        return question_text, str(ans)

highscore_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "highscores.json") #HIGHSCORES OR RECORDS START

def load_highscores():
    if os.path.exists(highscore_file):
        with open(highscore_file, "r") as file:
            data = json.load(file)
    else:
        data = {
            "EASY": None,
            "MEDIUM": None,
            "HARD": None
        }

    # Convert old time records into the new format
    for mode in ["EASY", "MEDIUM", "HARD"]:
        old_record = data.get(mode)

        if not isinstance(old_record, dict):
            data[mode] = {
                "TIME": old_record,
                "CORRECT": 0
            }
        else:
            old_record.setdefault("TIME", None)
            old_record.setdefault("CORRECT", 0)
            
    return data
            
def save_highscores():
    with open(highscore_file, "w") as file:
        json.dump(highscores, file, indent=4)  #HIGHSCORES OR RECORDS END
        
def start_game():
    global score
    score = 0
    test_play = False
    print("Hello! Welcome to the Grand Quiz!")
    while True:
        if settings["SELECTION"] == "WORDS":                                                                #DIFFICULTY PROMPT (WORDS)
            difficulty = input("Select Your Difficulty: EASY, MEDIUM or HARD! ").strip().upper()
        else:
            difficulty = input("Select Your Difficulty: 1 (Easy), 2 (Medium), 3 (Hard)! ").strip().upper()
                                                                                                            #DIFFICULTY PROMPT (NUMBERS)
        if difficulty == "STOP" or difficulty == ".": #STOP COMMAND
            exit()
        elif difficulty == "GAME_VERSION": #GAME VERSION
            print("Game Version:",v)
        elif difficulty == "HELP" or difficulty == "COMS": #HELP COMMAND
            print(Help0)
            print(Help1)
            print(Help2)
            print(Help8)
            print(Help9)
            print(Help7)
            print(Help3)
            print(Help4)
            print(Help5)
            print(Help6)
        elif difficulty == "RULES": #RULES COMMAND
            print(Rule1)
            print(Rule2)
            print(Rule3)
        elif difficulty == "RESET_TUTORIAL" or difficulty == "SCOM1": #TUTORIAL RESET or SCOM1
            settings["NEW_PLAYER"] = True
            save_settings()
            print()
            print()
            print()
            first_time_introduction()
        elif difficulty == "TEST_PLAY" or difficulty == "SCOM2": #TEST PLAY or SCOM2
            test_play = True
            print("YOU ARE CURRENTLY IN TESTING MODE")
        elif difficulty == "RESET_SETTINGS" or difficulty == "!&": #SETTINGS RESET
            settings["DIVIDE"] = ":"
            settings["MULTIPLY"] = "*"
            settings["SELECTION"] = "WORDS"
            save_settings()
            print("Settings Have Been Reset!")
        elif difficulty == "HIGHSCORES" or difficulty == "RECORDS": #HIGHSCORES
            print("🏆 GRAND QUIZ HIGH SCORES 🏆")

            for mode, record in highscores.items():
                print(mode)

                if record["TIME"] is None:
                    print("Fastest Time: No record yet!")
                else:
                    print("Fastest Time:", round(record["TIME"], 2), "seconds")

                print("Most Correct Answers:", record["CORRECT"])
        elif difficulty == "SETTINGS" or difficulty == "&": #START OF SETTINGS
            print("Your current settings are:")
            print("Divide Symbol:", settings["DIVIDE"])
            print("Multiply Symbol:", settings["MULTIPLY"])
            print("Difficulty Selection:", settings["SELECTION"])

            change = input("Type D, M or W to change settings: ").strip().upper()

            if change == "D":
                if settings["DIVIDE"] == ":":
                    settings["DIVIDE"] = "/"
                else:
                    settings["DIVIDE"] = ":"

                save_settings()
                print("Division symbol changed to:", settings["DIVIDE"])

            elif change == "M":
                if settings["MULTIPLY"] == "*":
                    settings["MULTIPLY"] = "×"
                else:
                    settings["MULTIPLY"] = "*"

                save_settings()
                print("Multiplication symbol changed to:", settings["MULTIPLY"])

            elif change == "W":
                if settings["SELECTION"] == "WORDS":
                    settings["SELECTION"] = "NUMBERS"
                else:
                    settings["SELECTION"] = "WORDS"

                save_settings()
                print("Difficulty selection changed to:", settings["SELECTION"])

            else:
                print("No Setting Changed!")  #END OF SETTINGS

        elif settings["SELECTION"] == "WORDS" and difficulty in ["EASY", "MEDIUM", "HARD"]: #DIFFICULTY INPUT (WORDS)
            break

        elif settings["SELECTION"] == "NUMBERS" and difficulty in ["1", "2", "3"]: #DIFFICULTY INPUT (NUMBERS)
            if difficulty == "1":
                difficulty = "EASY"
            elif difficulty == "2":
                difficulty = "MEDIUM"
            elif difficulty == "3":
                difficulty = "HARD"
            break 

        else:
            if settings["SELECTION"] == "WORDS":
                print("Invalid. Type in 'EASY', 'MEDIUM' or 'HARD'")
            else:
                print("Invalid. Type 1, 2 or 3.")

    start_time = time.perf_counter()
    completed = True
    questions_right = 0
    if test_play:
        total_questions = 100
    else:
        total_questions = 15

    for _ in range(total_questions):                                              #GAME SYSTEM
        question, correct_answer = generate_question(difficulty)
        answer = input(question).strip()

        if answer.lower() == "stop" or answer == ".":
            completed = False
            break
        elif answer == correct_answer:
            score = score + 10
            print(b,"!")
            questions_right =  questions_right + 1
        else:
            score = score - 10
            print(c,"!")

    end_time = time.perf_counter() #GAME FINISH
    total_time = end_time - start_time
    
    print(a,score)
    print("Time Taken:", round(total_time, 2), "seconds")
    print(questions_right,"/",total_questions,"Questions Correct")
    
    if completed and questions_right >= 1 and not test_play:

        # Time high score
        best_time = highscores[difficulty]["TIME"]

        if best_time is None or total_time < best_time:
            highscores[difficulty]["TIME"] = total_time
            print("🏆 NEW TIME RECORD!")
        else:
            print("Your Best Time Record:", round(best_time, 2), "seconds")

        # Correct-answer high score
        best_correct = highscores[difficulty]["CORRECT"]

        if questions_right > best_correct:
            highscores[difficulty]["CORRECT"] = questions_right
            print("🏆 NEW BEST CORRECT ANSWERS RECORD!")
        else:
            print("Your Most Correct Answers Record:", best_correct)

        save_highscores()

        
    while True:
            restart = input("Quiz Complete! Would you like to try again? y/n: ").strip().lower()

            if restart == "y":
                return True

            elif restart == "n":
                while True:
                    exitcom = input("Alright! You did amazing,see you next time! Type in x or exit() to leave: ").strip().lower()

                    if exitcom == "x" or exitcom == "exit()":
                        exit()
                    else:
                        print("Invalid exit command!")
            else:
                print("Invalid Command.")
try:
    settings = load_settings()
    highscores = load_highscores()
    first_time_introduction()

    while start_game():
        pass

except Exception as error:
    print("GAME ERROR:", error)
    input("Press Enter to close...")
