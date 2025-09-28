# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define p = Character("priest", color="#350b5c")
define s = Character("stranger", color="#042704")
define h = Character("heiress", color="#a02017")
define m = Character("maid", color="#d66fa1")
define so = Character("soldier", color="#c99917")
define pc = Character("(You)", color="#FFFFFF")
define narrator = Character(None)
image bg gathering cabin = "gathering cabin.png"
image bg wake up cabin = "wake up cabin.png"
image priest = "priest.png"
image stranger = "stranger.png"
image heiress = "heiress.png"
image maid = "maid.png"
image soldier = "soldier.png"
image game = "game.png"
# The game starts here.
label story_start:
    "You chose [game]."
    return

label start:
  image bg_main_intro_starting = im.Scale("main intro-starting.png", 1920, 1080)
  show bg_main_intro_starting 
  "To reach the final stop, one must be left behind..."
label background:
  image bg wake up cabin = im.Scale("wake up cabin.png", 1920, 1080)
  show bg wake up cabin
  "Where am i? How did i get here?" 
  "You wake up in a cabin, you see a body outside the window."
  "You need to choose your character to continue."
  "choose your character"
  menu: 
        "Priest":
            $ game = "priest"
            jump sprites
        "stranger":
            $ game = "stranger"
            jump sprites
        "heiress":
            $ game = "heiress"
            jump sprites    
        "maid":
            $ game = "maid"
            jump sprites
        "soldier":
            $ game = "soldier"
            jump sprites 
label sprites:
    image game = im.Scale("game.png", 700, 1200)
    show game at center
    "You saw that body outside, right? Who do you think killed them? Stranger, heiress, maid or soldier?"
    image bg_gathering_cabin = im.Scale("gathering cabin.png", 1920, 1080)
    show bg_gathering_cabin
    show game with Fade(1.0, 0.0, 1.0, color="#000")
    show priest at right
    "Priest" "That was scary, this must be a joke, right?"
    "Surely... I'm not sacrificing anymore people."
    show stranger at left
    "Well, hello there, wild train journey innit. My sisters are waiting for me in the countryside. Just gotta make it out alive."
    show heiress at center
    "ugh,peasant, get out of my way, cant you see i'm standing here. Folks like you shouldn't even be in first class."
    show maid at center
    "Sorry for her, she's a little bit entitled."
    show priest at right
    "A LITTLE BIT?!"
    show soldier at right
    "Calm down, this is all a hoax."
    "We need to figure out who did this, before the killer strikes again."
    image bg_gathering_cabin = im.Scale("gathering cabin.png", 1920, 1080)
    show bg_gathering_cabin
    hide priest with fade
    hide stranger with fade
    hide heiress with fade
    hide maid with fade
    hide soldier with fade
    show game with fade
    "Who do you think the killer is?"
    menu:
        "I think it was the stranger":
            $ game = "stranger"
            jump story_start
        "I think it was the heiress":
            $ game = "heiress"
            jump story_start
        "I think it was the maid":
            $ game = "maid"
            jump story_start
        "I think it was the soldier":
            $ game = "soldier"
            jump story_start
        "I think it was the priest":
            $ game = "priest"
            jump story_start
    "You all gather in the cabin to discuss who the killer is."
    "You all reach the final stop, and the killer is arrested."
    return

