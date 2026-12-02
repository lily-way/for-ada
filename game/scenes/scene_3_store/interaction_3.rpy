################################################################################
## Scene 3 - Interaction 3
################################################################################


################################################################################
## Backgrounds
################################################################################

image bg martin_clothed_torso_night = Composite(
    (2300, 1200),
    (0, 0), "bg martin_clothed_torso",
    (0, 0), "bg night_overlay"
)

image bg martin_exposed_torso_night = Composite(
    (2300, 1200),
    (0, 0), "bg martin_exposed_torso",
    (0, 0), "bg night_overlay"
)

image bg martin_exposed_ribcage_night = Composite(
    (2300, 1200),
    (0, 0), "bg martin_exposed_ribcage",
    (0, 0), "bg night_overlay"
)

image bg martin_exposed_organs_night = Composite(
    (2300, 1200),
    (0, 0), "bg martin_exposed_organs",
    (0, 0), "bg night_overlay"
)

image bg martin_no_lungs_night = Composite(
    (2300, 1200),
    (0, 0), "bg martin_no_lungs",
    (0, 0), "bg night_overlay"
)


################################################################################
## State
################################################################################

default scene_3_interaction_3_clothed_torso_done = False
default scene_3_interaction_3_exposed_torso_done = False
default scene_3_interaction_3_exposed_ribcage_done = False
default scene_3_interaction_3_exposed_organs_done = False


################################################################################
## Interactions
################################################################################

define scene_3_interaction_3_clothed_torso_objects = [

    Interaction(
        name="martin_clothed_torso",
        interaction_type="interact",
        area=(747, 118, 758, 958),
        action="scene_3_interaction_3_clothed_torso",
        completed="scene_3_interaction_3_clothed_torso_done",
        mandatory=True
    ),

]

define scene_3_interaction_3_exposed_torso_objects = [

    Interaction(
        name="martin_exposed_torso",
        interaction_type="interact",
        area=(842, 223, 571, 751),
        action="scene_3_interaction_3_exposed_torso",
        completed="scene_3_interaction_3_exposed_torso_done",
        mandatory=True
    ),

]

define scene_3_interaction_3_exposed_ribcage_objects = [

    Interaction(
        name="martin_exposed_ribcage",
        interaction_type="interact",
        area=(977, 70, 257, 831),
        action="scene_3_interaction_3_exposed_ribcage",
        completed="scene_3_interaction_3_exposed_ribcage_done",
        mandatory=True
    ),

]

define scene_3_interaction_3_exposed_organs_objects = [

    Interaction(
        name="martin_exposed_organs",
        interaction_type="interact",
        area=(872, 77, 472, 408),
        action="scene_3_interaction_3_exposed_organs",
        completed="scene_3_interaction_3_exposed_organs_done",
        mandatory=True
    ),

]


################################################################################
## Scene
################################################################################

label scene_3_interaction_3:

    $ progress_interactions = scene_3_interaction_3_clothed_torso_objects
    $ progress_open = False

    scene expression Solid("#000000")
    with Dissolve(0.5)

    scene bg martin_clothed_torso_night at background_pan
    with Dissolve(0.5)

    show headshot_cait bloody_focus at headshot_left, speaking
    cait "(That was loud. I’ll have to work quickly.)"

    hide headshot_cait

    show bg martin_clothed_torso_night at background_pan

    while not scene_3_interaction_3_clothed_torso_done:

        call screen interaction_screen(
            scene_3_interaction_3_clothed_torso_objects
        )

        call expression _return from _call_expression_14

    $ progress_interactions = scene_3_interaction_3_exposed_torso_objects

    while not scene_3_interaction_3_exposed_torso_done:

        call screen interaction_screen(
            scene_3_interaction_3_exposed_torso_objects
        )

        call expression _return from _call_expression_15

    $ progress_interactions = scene_3_interaction_3_exposed_ribcage_objects

    while not scene_3_interaction_3_exposed_ribcage_done:

        call screen interaction_screen(
            scene_3_interaction_3_exposed_ribcage_objects
        )

        call expression _return from _call_expression_16

    $ progress_interactions = scene_3_interaction_3_exposed_organs_objects

    while not scene_3_interaction_3_exposed_organs_done:

        call screen interaction_screen(
            scene_3_interaction_3_exposed_organs_objects
        )

        call expression _return from _call_expression_17

    $ progress_interactions = None
    $ progress_open = False

    return


################################################################################
## Mandatory Interaction - Clothed Torso
################################################################################

label scene_3_interaction_3_clothed_torso:

    scene bg martin_exposed_torso_night at background_pan

    play sound "audio/sound_effects/tear_fabric.mp3"

    pause 0.5

    martins_wife "Martin?!"
    martins_wife "What’s going on down there?!"

    $ scene_3_interaction_3_clothed_torso_done = True

    show bg martin_exposed_torso_night at background_pan

    return


################################################################################
## Mandatory Interaction - Exposed Torso
################################################################################

label scene_3_interaction_3_exposed_torso:

    show bg martin_exposed_torso_night at background_freeze

    menu:

        "Butcher Martin":

            play sound "audio/sound_effects/chop_meat.mp3"

            scene bg martin_exposed_ribcage_night at background_pan
            with Fade(0.3, 1.0, 0.3)

            martins_wife "This better not be another one of your practical jokes!"

            $ scene_3_interaction_3_exposed_torso_done = True

            show bg martin_exposed_ribcage_night at background_pan

    return


################################################################################
## Mandatory Interaction - Exposed Ribcage
################################################################################

label scene_3_interaction_3_exposed_ribcage:

    play sound "audio/sound_effects/skin_peel.mp3"

    pause 0.5

    scene bg martin_exposed_organs_night at background_pan

    pause 1.0

    show headshot_cait bloody_smile at headshot_left, speaking
    cait "(Look at those beautiful new lungs.)"

    hide headshot_cait

    martins_wife "Martin, I’m coming down!"

    $ scene_3_interaction_3_exposed_ribcage_done = True

    show bg martin_exposed_organs_night at background_pan

    return


################################################################################
## Mandatory Interaction - Exposed Organs
################################################################################

label scene_3_interaction_3_exposed_organs:

    play sound "audio/sound_effects/organ_removal.mp3"

    pause 0.1

    scene bg martin_no_lungs_night at background_pan

    pause 0.3

    show headshot_cait bloody_smile at headshot_left, speaking
    cait "(Thank you, Martin…)"

    hide headshot_cait

    play sound "audio/sound_effects/stairs_d9_walk.mp3"

    pause 2.0

    martins_wife "Martin…?"

    $ scene_3_interaction_3_exposed_organs_done = True

    return
