# 游戏的脚本可置于此文件中。

# 声明此游戏使用的角色。颜色参数可使角色姓名着色。

define e = Character("You")
default Satisfaction = 0
default cat_count = 0
default admire_cat = False
image 1 = Transform("1.jpg", xysize=(1920, 1080))
image 2 = Transform("2.jpg", xysize=(1920, 1080))
image 3 = Transform("3.jpg", xysize=(1920, 1080))
image 4 = Transform("4.jpg", xysize=(1920, 1080))
image 6 = Transform("6.jpg", xysize=(1920, 1080))



# 游戏在此开始。

label start:

    scene 1

    e "The sun slowly enters the room."

    e "You open your eyes."

    menu:
        "How do you start your morning"
        "Do morning exercise":
            $ Satisfaction += 8
            e "You do morning exercise."        
        "Eat breakfast":
            $ Satisfaction += 10
            e "You eat breakfast."
        "Go back to sleep":
            $ Satisfaction += 5
            e "You go back to sleep."

   

    scene 3

    e "You leave home and start walking through the city."
    e "Nothing extraordinary is happening."
    e "But maybe extraordinary moments don't always look extraordinary."
    
    scene 2

    e "A cat is sitting beside you."
    e "It looks at you as if it has known you forever."
    
    menu:
        "A cat is sitting beside you. What do you do?"
        "Stop and admire it.":
            $ Satisfaction += 10
            $ cat_count += 1
            e "You stop and admire the cat."
            e "It purrs and rubs against your leg."
        "Keep walking.":
            $ Satisfaction += 0
            e "You keep walking."
            e "The cat follows you for a while, then runs away."

    label after_cat:
    if cat_count > 0:
        e "You feel a sense of warmth and happiness from the encounter with the cat."
    else:
        e "You continue your walk, feeling a bit lonely without the cat's company."       

    scene 6

    e "You didn't bring an umbrella."
    e "Your perfect day is going wrong."
    e "What do you do?"
    
    menu:
        "Get angry":
            $ Satisfaction -= 20
        "Dance in the rain":
            $ Satisfaction += 12
        "Hide in the convenience store":
            $ Satisfaction += 8

    scene 4

    e "The rain has stopped."

    e "The sun begins to set."

    e "You sit in a quiet park."

   
    scene 1

    if Satisfaction >= 90:
        e "Happy ending!"
        e "You found happiness in every little moment."

    if Satisfaction < 30:
        e "Unexpected ending."
        e "Your day wasn't perfect."

    if cat_count > 0:
        e "You may have lost some happiness..."
        e "But you gained a new friend!"

    e "The day ends, and you go to sleep."

    scene black

    jump ending

default no_btn_x = 0.7
default no_btn_y = 0.6
default ending_answer = ""


init python:
    def move_no():
        store.no_btn_x = renpy.random.uniform(0.05, 0.85)
        store.no_btn_y = renpy.random.uniform(0.35, 0.85)
        renpy.restart_interaction()

label ending:

    scene black

    $ ending_answer = ""

    call screen ending_choice

    if ending_answer == "yes":
        jump yes_ending

label yes_ending:

    e "Nice job! Good night!"
    e "Thank you for playing! I hope you enjoyed your perfect day."

    return

screen ending_choice():

    text "Are you satisfied?":
        xalign 0.5
        yalign 0.25
        size 50

    textbutton "Yes":
        xalign 0.3
        yalign 0.6
        action [SetVariable("ending_answer", "yes"), Return()]

    textbutton "No":
        xalign no_btn_x
        yalign no_btn_y
        hovered Function(move_no)
        action NullAction()

return