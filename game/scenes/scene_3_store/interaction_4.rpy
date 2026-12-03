################################################################################
## Scene 3 - Interaction 4
################################################################################


################################################################################
## Backgrounds
################################################################################

image bg wife_clothed_torso_night = Composite(
    (2300, 1200),
    (0, 0), "bg wife_clothed_torso",
    (0, 0), "bg night_overlay"
)

image bg wife_exposed_torso_night = Composite(
    (2300, 1200),
    (0, 0), "bg wife_exposed_torso",
    (0, 0), "bg night_overlay"
)

image bg wife_incision_night = Composite(
    (2300, 1200),
    (0, 0), "bg wife_incision",
    (0, 0), "bg night_overlay"
)

image bg wife_exposed_organs_night = Composite(
    (2300, 1200),
    (0, 0), "bg wife_exposed_organs",
    (0, 0), "bg night_overlay"
)

image bg wife_no_heart_night = Composite(
    (2300, 1200),
    (0, 0), "bg wife_no_heart",
    (0, 0), "bg night_overlay"
)


################################################################################
## State
################################################################################

default scene_3_interaction_4_clothed_torso_done = False
default scene_3_interaction_4_exposed_torso_done = False
default scene_3_interaction_4_incision_done = False
default scene_3_interaction_4_exposed_organs_done = False


################################################################################
## Interactions
################################################################################

define scene_3_interaction_4_clothed_torso_objects = [

    Interaction(
        name="wife_clothed_torso",
        interaction_type="interact",
        area=(763, 5, 695, 1073),
        action="scene_3_interaction_4_clothed_torso",
        completed="scene_3_interaction_4_clothed_torso_done",
        mandatory=True
    ),

]

define scene_3_interaction_4_exposed_torso_objects = [

    Interaction(
        name="wife_exposed_torso",
        interaction_type="interact",
        area=(829, 211, 619, 891),
        action="scene_3_interaction_4_exposed_torso",
        completed="scene_3_interaction_4_exposed_torso_done",
        mandatory=True
    ),

]

define scene_3_interaction_4_incision_objects = [

    Interaction(
        name="wife_incision",
        interaction_type="interact",
        area=(829, 211, 619, 891),
        action="scene_3_interaction_4_incision",
        completed="scene_3_interaction_4_incision_done",
        mandatory=True
    ),

]

define scene_3_interaction_4_exposed_organs_objects = [

    Interaction(
        name="wife_exposed_organs",
        interaction_type="interact",
        area=(961, 234, 219, 382),
        action="scene_3_interaction_4_exposed_organs",
        completed="scene_3_interaction_4_exposed_organs_done",
        mandatory=True
    ),

]


################################################################################
## Scene
################################################################################

label scene_3_interaction_4:

    $ progress_interactions = scene_3_interaction_4_clothed_torso_objects
    $ progress_open = False

    scene bg wife_clothed_torso_night at background_pan
    with fade

    show headshot_cait bloody_focus at headshot_left, speaking
    cait "(Now I can focus.)"

    hide headshot_cait

    show bg wife_clothed_torso_night at background_pan

    while not scene_3_interaction_4_clothed_torso_done:

        call screen interaction_screen(
            scene_3_interaction_4_clothed_torso_objects
        )

        call expression _return from _call_expression_18

    $ progress_interactions = scene_3_interaction_4_exposed_torso_objects

    while not scene_3_interaction_4_exposed_torso_done:

        call screen interaction_screen(
            scene_3_interaction_4_exposed_torso_objects
        )

        call expression _return from _call_expression_19

    $ progress_interactions = scene_3_interaction_4_incision_objects

    while not scene_3_interaction_4_incision_done:

        call screen interaction_screen(
            scene_3_interaction_4_incision_objects
        )

        call expression _return from _call_scene_3_interaction_4_incision_expression

    $ progress_interactions = scene_3_interaction_4_exposed_organs_objects

    while not scene_3_interaction_4_exposed_organs_done:

        call screen interaction_screen(
            scene_3_interaction_4_exposed_organs_objects
        )

        call expression _return from _call_expression_20

    $ progress_interactions = None
    $ progress_open = False

    return


################################################################################
## Mandatory Interaction - Clothed Torso
################################################################################

label scene_3_interaction_4_clothed_torso:

    scene bg wife_exposed_torso_night at background_pan

    play sound "audio/sound_effects/tear_fabric.mp3"

    pause 0.5

    $ scene_3_interaction_4_clothed_torso_done = True

    show bg wife_exposed_torso_night at background_pan

    return


################################################################################
## Mandatory Interaction - Exposed Torso
################################################################################

label scene_3_interaction_4_exposed_torso:

    show bg wife_exposed_torso_night at background_freeze

    menu:

        "Butcher Martin's wife":

            play sound "audio/sound_effects/chop_meat.mp3"

            scene bg wife_incision_night at background_pan
            with Fade(0.3, 1.0, 0.3)

            $ scene_3_interaction_4_exposed_torso_done = True

            show bg wife_incision_night at background_pan

    return


################################################################################
## Mandatory Interaction - Incision
################################################################################

label scene_3_interaction_4_incision:

    play sound "audio/sound_effects/skin_peel.mp3"

    pause 0.5

    scene bg wife_exposed_organs_night at background_pan

    pause 1.0

    show headshot_cait bloody_focus at headshot_left, speaking
    cait "(A brand-new heart.)"

    cait "(Just like Martin said.)"

    hide headshot_cait

    $ scene_3_interaction_4_incision_done = True

    show bg wife_exposed_organs_night at background_pan

    return


################################################################################
## Mandatory Interaction - Exposed Organs
################################################################################

label scene_3_interaction_4_exposed_organs:

    play sound "audio/sound_effects/organ_removal.mp3"

    pause 0.1

    scene bg wife_no_heart_night at background_freeze

    pause 0.3

    menu:

        "Place heart in cooler":

            play sound "audio/sound_effects/gas_release.mp3"

            pause 1.0

            show bg wife_no_heart_night at background_pan

            $ scene_3_interaction_4_exposed_organs_done = True

    return
