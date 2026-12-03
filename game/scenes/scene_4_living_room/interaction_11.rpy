################################################################################
## Scene 4 - Interaction 11 — Restore Ada
################################################################################


################################################################################
## Images
################################################################################

image bg ada_tubes = Composite(
    (2300, 1200),
    (0, 0), "bg ada_healthy_both",
    (0, 0), "bg ada_tube_1",
    (0, 0), "bg ada_tube_2",
    (0, 0), "bg ada_tube_3",
    (0, 0), "bg ada_tube_4",
    (0, 0), "bg ada_tube_5"
)

image bg ada_tubes_night = Composite(
    (2300, 1200),
    (0, 0), "bg ada_tubes",
    (0, 0), "bg night_overlay"
)

image bg ada_restored_open_night = Composite(
    (2300, 1200),
    (0, 0), "bg ada_restored_open",
    (0, 0), "bg night_overlay"
)

image bg ada_restored_sealed_night = Composite(
    (2300, 1200),
    (0, 0), "bg ada_restored_sealed",
    (0, 0), "bg night_overlay"
)

image bg ada_restored_sealed_hand_night = Composite(
    (2300, 1200),
    (0, 0), "bg ada_restored_sealed_hand",
    (0, 0), "bg night_overlay"
)


################################################################################
## State
################################################################################

default scene_4_interaction_11_torso_done = False


################################################################################
## Interactions
################################################################################

define scene_4_interaction_11_objects = [

    Interaction(
        name="ada_torso",
        interaction_type="interact",
        area=(848, 126, 580, 851),
        action="scene_4_interaction_11_torso",
        completed="scene_4_interaction_11_torso_done",
        mandatory=True
    ),

]


################################################################################
## Scene
################################################################################

label scene_4_interaction_11:
    $ renpy.music.set_volume(0.75, 1.0, channel="music")

    $ progress_interactions = scene_4_interaction_11_objects
    $ progress_open = False

    scene bg ada_healthy_both_night at background_pan
    with Fade(1.0, 2.0, 1.0)

    while not scene_4_interaction_11_torso_done:

        call screen interaction_screen(
            scene_4_interaction_11_objects
        )

        call expression _return from _call_expression_24

    hide headshot_cait

    $ progress_interactions = None
    $ progress_open = False

    return


################################################################################
## Ada's Torso
################################################################################

label scene_4_interaction_11_torso:

    if scene_4_interaction_11_torso_done:
        return

    show bg ada_healthy_both_night at background_freeze

    menu:

        "Hook up Ada to D9’s fluids":
            pass

    scene bg ada_tubes_night at background_fixed
    with fade

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "Come back to me, Ada."

    cait "I’ll remake your body as many times as it takes."

    scene bg ada_restored_open_night at background_fixed
    with fade

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "All I want is to see you being your whole self."

    cait "You love it almost as much as I do."

    hide headshot_cait

    menu:

        "Sew her up":
            pass

    scene bg ada_restored_sealed_night at background_fixed
    with fade

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "You’re good as new, baby."

    scene bg ada_restored_sealed_hand_night at background_fixed

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "I can’t wait to see you again."

    hide headshot_cait

    $ scene_4_interaction_11_torso_done = True

    return
