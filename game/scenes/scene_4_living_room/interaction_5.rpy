################################################################################
## Scene 4 - Interaction 5
################################################################################


################################################################################
## Backgrounds
################################################################################

image bg ada_no_organs_night = Composite(
    (2300, 1200),
    (0, 0), "bg ada_no_organs",
    (0, 0), "bg night_overlay"
)

image bg ada_no_heart_night = Composite(
    (2300, 1200),
    (0, 0), "bg ada_no_heart",
    (0, 0), "bg night_overlay"
)

image bg ada_no_lungs_night = Composite(
    (2300, 1200),
    (0, 0), "bg ada_no_lungs",
    (0, 0), "bg night_overlay"
)


################################################################################
## State
################################################################################

default scene_4_interaction_5_heart_done = False
default scene_4_interaction_5_lungs_done = False


################################################################################
## Interactions
################################################################################

define scene_4_interaction_5_objects = [

    Interaction(
        name="ada_heart",
        interaction_type="interact",
        area=(1047, 634, 187, 297),
        action="scene_4_interaction_5_heart",
        completed="scene_4_interaction_5_heart_done",
        mandatory=True
    ),

    Interaction(
        name="ada_lungs",
        interaction_type="interact",
        area=(1023, 156, 229, 364),
        action="scene_4_interaction_5_lungs",
        completed="scene_4_interaction_5_lungs_done",
        mandatory=True
    ),

]


################################################################################
## Scene
################################################################################

label scene_4_interaction_5:
    $ renpy.music.set_volume(0.75, 1.0, channel="music")

    $ progress_interactions = scene_4_interaction_5_objects
    $ progress_open = False

    scene bg ada_healthy_neither_night at background_fixed
    with Fade(1.0, 2.5, 1.0)

    show headshot_cait bloody_worry at headshot_left, speaking
    cait "What a horrible night…"

    cait "I’m glad you aren’t awake to see all this."

    cait "You deserve better."

    show headshot_cait bloody_sweet at headshot_left, speaking
    cait "You always have."

    hide headshot_cait

    show bg ada_healthy_neither_night at background_pan

    while not (
        scene_4_interaction_5_heart_done
        and scene_4_interaction_5_lungs_done
    ):

        call screen interaction_screen(
            scene_4_interaction_5_objects
        )

        call expression _return from _call_expression_31

    $ progress_interactions = None
    $ progress_open = False

    return


################################################################################
## Ada's Heart
################################################################################

label scene_4_interaction_5_heart:

    if scene_4_interaction_5_heart_done:
        return

    $ scene_4_interaction_5_heart_done = True

    call scene_4_interaction_5_update_background from _call_scene_4_interaction_5_update_background

    return


################################################################################
## Ada's Lungs
################################################################################

label scene_4_interaction_5_lungs:

    if scene_4_interaction_5_lungs_done:
        return

    $ scene_4_interaction_5_lungs_done = True

    call scene_4_interaction_5_update_background from _call_scene_4_interaction_5_update_background_1

    return


################################################################################
## Update Background
################################################################################

label scene_4_interaction_5_update_background:

    if (
        scene_4_interaction_5_heart_done
        and scene_4_interaction_5_lungs_done
    ):

        show bg ada_no_organs_night at background_pan

        play sound "audio/sound_effects/organ_removal.mp3"

        with None

        pause 1.0

    elif scene_4_interaction_5_heart_done:

        show bg ada_no_heart_night at background_pan

        play sound "audio/sound_effects/organ_removal.mp3"

    elif scene_4_interaction_5_lungs_done:

        show bg ada_no_lungs_night at background_pan

        play sound "audio/sound_effects/organ_removal.mp3"

    return
