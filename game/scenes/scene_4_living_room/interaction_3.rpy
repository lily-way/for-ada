################################################################################
## Scene 4 - Interaction 3 — Opening Ada
################################################################################


################################################################################
## Backgrounds
################################################################################

image bg ada_hand_1_night = Composite(
    (2300, 1913),
    (0, 0), "bg ada_hand_1",
    (0, 0), Transform("bg night_overlay", xysize=(2300, 1913))
)

image bg ada_hand_2_night = Composite(
    (2300, 1913),
    (0, 0), "bg ada_hand_2",
    (0, 0), Transform("bg night_overlay", xysize=(2300, 1913))
)

image bg ada_healthy_neither_night = Composite(
    (2300, 1200),
    (0, 0), "bg ada_healthy_neither",
    (0, 0), "bg night_overlay"
)


################################################################################
## Camera
################################################################################

transform scene_4_interaction_3_pan_down:

    xalign 0.5
    yalign 0.0

    linear 1.0 yalign 1.0


################################################################################
## Scene
################################################################################

label scene_4_interaction_3:

    $ progress_interactions = None
    $ progress_open = False

    scene bg ada_hand_1_night at background_fixed
    with Fade(1.0, 2.0, 1.0)

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "There you are."

    cait "My Ada."

    cait "Show me how you’re doing, yeah?"

    hide headshot_cait

    menu:

        "Open her up":
            pass

    play sound "audio/sound_effects/skin_peel.mp3"

    pause 0.5

    scene bg ada_hand_2_night at background_fixed
    with fade

    call single_blur from _call_single_blur_15

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "You’re perfect."

    hide headshot_cait

    call single_blur from _call_single_blur_16

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "So full of life."

    hide headshot_cait

    call single_blur from _call_single_blur_17

    menu:

        "REMEMBER.":
            call scene_4_memory_next from _call_scene_4_memory_next_8

    scene bg ada_hand_2_night at background_fixed
    with fade

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "I’ll never get tired of doing this, Ada."

    cait "No matter the cost."

    cait "Nothing could be worth more than two more years with you."

    hide headshot_cait

    menu:

        "Fix Ada":
            pass

    show bg ada_hand_2_night at scene_4_interaction_3_pan_down

    play sound "audio/sound_effects/skin_peel.mp3"

    pause 0.5

    scene bg ada_healthy_neither_night at background_fixed
    with fade

    show headshot_cait bloody_worry at headshot_left, speaking
    cait "My poor baby."

    cait "I should have taken care of this sooner."

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "Don’t worry now, okay?"

    hide headshot_cait

    call single_blur from _call_single_blur_18

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "We’ve come so far together."

    hide headshot_cait

    call single_blur from _call_single_blur_19

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "We’ve grown so much."

    hide headshot_cait

    call single_blur from _call_single_blur_20

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "I’ll save you every time."

    hide headshot_cait

    return
