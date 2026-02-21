#============================================================
# variables =============================================
import time
import random

# COOLTYPE ==============================================
from colorama import Fore,Back,Style

def cooltype(text='Rian',interval=0.01,nextline = True):
    for item in text:
        print(item,end='',flush=True)
        time.sleep(interval)
    if nextline:
        print('\n')

def cooltypefast(text='Rian',interval=0.01,nextline = True):
    for item in text:
        print(item,end='',flush=True)
        time.sleep(interval)
    if nextline:
        print('\n')
        
def cooltypecolour(text='Rian',interval=0.05,colour=Fore.MAGENTA,nextline = True):
    print(colour)
    cooltype(text,0.05)
    print(Style.RESET_ALL)
    if nextline:
        print('\n')
        
def coolinput(text='',interval=0.01):
    for item in text:
        print(item,end='')
        time.sleep(interval)
    return input()

#=======================================

DICE_ART = {
    1: (
        "┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘",
    ),
    2: (
        "┌─────────┐",
        "│  ●      │",
        "│         │",
        "│      ●  │",
        "└─────────┘",
    ),
    3: (
        "┌─────────┐",
        "│  ●      │",
        "│    ●    │",
        "│      ●  │",
        "└─────────┘",
    ),
    4: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│         │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    5: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│    ●    │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    6: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
}
DIE_HEIGHT = len(DICE_ART[1])
DIE_WIDTH = len(DICE_ART[1][0])
DIE_FACE_SEPARATOR = " "

#QUESTIONS ===============================================================
QUESTIONS = {
    "whats your name?": [
        "Cinnamon Roll", "Max", "Maximilian Julius Arun Lipner", "Maxy Moxy Moo Moo", "i mean.. you do be all of them to me (and more) <3"
    ],
    "whats your age?": [
        "17", "16", "YOUNGER THAN YOU (the writer of this quiz) HA HA", "age is only a concept. I am eternally 100000 years old (unc status achieved)", "say whaaaat"
    ],
    "who the prettiest baby ever?": [
        "me!", "me", "me?", "me.", "Yes you should indeed be enthusiastic, because its true :D <3"
    ],
    "If you got that wrong.. here’s another try!\n Who the cutest, sweetest baby ever?": [
        "me", "me", "me", "me", "well.. all are correct, you just ain’t lucky today (dont buy gold) \n (i jus love gambling too much mb)"
    ],
    "What have I thrown at you the most?": [
        "Octopus", "Hands", "Blähaj", "Ladybug pillow", "He's behind me isn't he... ( I wish :( )"
    ],
    "Pick a suit \n (no bias towards big 2 whatsoever - hopefully that makes some sense) ": [
        "Heart", "Spade", "Club", "Diamond", "I mean I did say no bias, but you stole my heart  ;) <3"
    ],
    "What things have i NOT broken? \n (Difficult question I know)": [
        "Toaster", "Fridge", "Power bank", "Weighing scale", "Yeah i burnt myself on the toaster, so I suppose I broke myself… philosopi?"
    ],
    "you so jazz": [
        "Am7 - Dm7 - G7 - Cmaj7", "Cmaj7 - G7 - Cmaj7 - G7", "Fmaj7 -  Em7 -  Dm7 - Dm7b5", "Gmaj7 - B9 - Fm7 -D9", "uhh hopefully you know the chords but I feautured Fly me to the Moon, Valentine, Moon River and The Girl from Ipanema :)"
    ],
    "To sudo or not to sudo.. that is the question (literally)": [
        "WAIT SUDOKU?!", "sudo", "no sudo", "sudoku", "yeah i was surprised as you were when sudoku popped up as an option.. literally didn’t type that whattt"
    ],
    "egg": [
        "-in the bin", "-cellent", "-citing" , "-hausting" ,"a travesty.. (it haunts me)"
    ],
    "noot": [
        "nooooot", "noot" , "nooot", "noooooooooooooot", "I mean.. gotta trust your gut with that one (you find it in your soul)"
    ],
    "okok who physiciqued the most physicques ?!>~$]$,*]": [
        "red", "blue", "green", "yellow", "ok i may have accidentally used the kahoot format.. \n (the colours did not matter - purple is the only correct answer)"
    ],
    "Whats this hex code? \n #fa887f \n IF I CATCH YOU CHEATING RICKY- IF I CAT-": [
        "Red", "Blue", "Green", "Yellow", "yep still stuck in the kahoot.. may need to reset this quiz\n (don't actually reset it!!)"
    ],
     "Okok just to check again for the security questions… obviously.. \n whos the prettiest, cutest, sweetest, adorablest \n(? ich kann nicht Englisch sprechen :( ?)\n beautifuliest baby everrr?": [
        "me", "me", "me", "me", "hehe all are right I just couldn't be asked to code this me sorrry"
    ],
    "One last captcha cuz yk we don’t want to *steal* a robots data :) \n -> 1 /_0\/3 ¥0|_| !": [
        "I LOVE YOU !", "I love you !", "):&28:7€€&", "1 /_0\/3 ¥0|_| !", "man captchas sure are tough \n (if you failed though its means your human, so i suppose its a win!"
    ],
    
 } #this is held in a dictionary format!

#========================================================
# subprograms ------------------------------

def roll_dice(num_dice):
    roll_results = []
    for _ in range(num_dice):
        roll = random.randint(1, 6)
        roll_results.append(roll)
    return roll_results

# generating ascii subprograms -------------

def generate_dice_faces_diagram(dice_values):
    dice_faces = _get_dice_faces(dice_values)
    dice_faces_rows = _generate_dice_faces_rows(dice_faces)

    width = len(dice_faces_rows[0])
    diagram_header = " RESULTS ".center(width, "~")

    dice_faces_diagram = "\n".join([diagram_header] + dice_faces_rows)
    return dice_faces_diagram

def _get_dice_faces(dice_values):
    dice_faces = []
    for value in dice_values:
        dice_faces.append(DICE_ART[value])
    return dice_faces

def _generate_dice_faces_rows(dice_faces):
    dice_faces_rows = []
    for row_idx in range(DIE_HEIGHT):
        row_components = []
        for die in dice_faces:
            row_components.append(die[row_idx])
        row_string = DIE_FACE_SEPARATOR.join(row_components)
        dice_faces_rows.append(row_string)
    return dice_faces_rows


#actually running the quiz
def run_quiz(QUESTIONS):
    num_correct = 0
    cooltype("Aight we (hackermen.com) need your security details cuz we noticed it was your birthday and there was lowkey a breach twin and it ain’t looking good\n")
    cooltype("I promise ts ain't shady, just need you to answer some questions (that are 100% needed) to fix it up:)\n")
    
    musicvalid = False
    while musicvalid == False:
        cooltype("Before you start please put on this song on loop : \n[ Death By Glamour by Toby Fox ] \n(this is for me - it's an undertale reference)\n")
        musicdone = coolinput("Please type Y when you have done so : ")
        if musicdone.upper() == "Y":
            musicvalid = True
        print("\n")
    
    ssn = coolinput("okok now the mood is set, but to ease you in... \n Whats your social security number? \n -> ")
    cooltype("\n peeeerfect okay now the questions will ensue.. good luck! \n (wait you don't need luck for a security details quiz whoops)\n")
    

    for question, alternatives in QUESTIONS.items():
        correct_answer = alternatives[0]
        cooltype((f"{question}"))
        options = alternatives[0:4]
        sorted_alternatives = sorted(options, key=lambda x: random.random())
        #sorted_alternatives = sorted(alternatives[0:4]) #sorted sorts things alphabetically
        for label, alternative in enumerate(sorted_alternatives): #enumerate changes the data into the data with their index
            cooltypefast(f"  {label+1}) {alternative}")
        
        while True:
            try:
                answer_label = int(input("Your answer: "))
                if 1 <= answer_label <= len(sorted_alternatives):
                    break
                print(f"Pick a number between 1 and {len(sorted_alternatives)} >:0!")
            except ValueError:
                print("Pick a number >:0!")
        answer = sorted_alternatives[answer_label-1]
        
        if answer == correct_answer:
            cooltype("Correct! Yippee :D\n")
            num_correct +=1
            time.sleep(2)
        else:
            cooltype(f"The answer is {correct_answer!r}, not {answer!r}") #r is for raw string so no \ is taken literally
            cooltype(alternatives[4])
            time.sleep(2)
            print("\n")
            

#  dice rolling time
    cooltype(f"\nYou got {num_correct} out of {len(QUESTIONS)} questions correct!")
    cooltype(f"HOWEVER")
    cooltype("Just a quick test of luck happening here... \n yk normal cybersecurity stuff\n (ignore the six sided dice being rolled)\n")
    time.sleep(2)
    results = roll_dice(1)
    cooltype(generate_dice_faces_diagram(results))
    cooltype(f"You have indeed rolled a {results}!\nHow exciting!\n")
    true_result = num_correct*results[0]
    cooltype(f"Your true score *cough security details correctness* is {true_result} out of {len(QUESTIONS)*6}")
    cooltype("Please send back a photo of your results :0\n and feel free to play again to see all of the messages or perhaps to gain the perfect score (with memory..)")
    cooltype("Thank you for participating in the stealing of your own data :D \n (happy birthday my love :) \n Me hope you have the most amazing day everrr and I love you sososososo much!!! <333)")
    cooltype("note 21/2/26 : I probs will be on my plane by the time you play this but me hope you like :)")
    
# main code -------------------------
run_quiz(QUESTIONS)
