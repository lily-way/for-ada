################################################################################
## End Credits
################################################################################


################################################################################
## Credit Screen
################################################################################

screen credit_slide(heading, names=""):

    modal True

    add Solid("#000000")

    vbox:

        align (0.5, 0.5)
        spacing 25

        if names:

            text heading:
                size 36
                color "#FFFFFF"
                xalign 0.5
                text_align 0.5

            text names:
                size 56
                color "#FFFFFF"
                xalign 0.5
                text_align 0.5

        else:

            text heading:
                size 56
                color "#FFFFFF"
                xalign 0.5
                text_align 0.5


################################################################################
## Transitions
################################################################################

define credit_fade = Dissolve(0.5)


################################################################################
## Credits
################################################################################

label end_credits:

    $ progress_interactions = None
    $ progress_open = False

    window hide

    scene black
    with fade

    $ renpy.pause(1.5, modal=False, hard=True)


    ############################################################################
    ## Original Story
    ############################################################################

    show screen credit_slide(
        "Original Story by",
        "Mia Chevere"
    )
    with credit_fade

    $ renpy.pause(2.0, modal=False, hard=True)

    hide screen credit_slide
    with credit_fade


    ############################################################################
    ## Narrative Adaptation
    ############################################################################

    show screen credit_slide(
        "Narrative Adaptation by",
        "Ivy Mahncke"
    )
    with credit_fade

    $ renpy.pause(2.0, modal=False, hard=True)

    hide screen credit_slide
    with credit_fade


    ############################################################################
    ## Art
    ############################################################################

    show screen credit_slide(
        "Art by",
        "Mia Chevere"
    )
    with credit_fade

    $ renpy.pause(2.0, modal=False, hard=True)

    hide screen credit_slide
    with credit_fade


    ############################################################################
    ## Gameplay
    ############################################################################

    show screen credit_slide(
        "Gameplay by",
        "Lily Wei"
    )
    with credit_fade

    $ renpy.pause(2.0, modal=False, hard=True)

    hide screen credit_slide
    with credit_fade


    ############################################################################
    ## Voice Acting
    ############################################################################

    show screen credit_slide(
        "Voice Acting",
        "{size=32}Cait's Scream{/size}\n"
        "Maddy Fahey\n\n"
        "{size=32}Martin's Wife's Scream{/size}\n"
        "Amia Georges"
    )
    with credit_fade

    $ renpy.pause(2.0, modal=False, hard=True)

    hide screen credit_slide
    with credit_fade


    ############################################################################
    ## Music and Sound Effects
    ############################################################################

    show screen credit_slide(
        "Music and Sound Effects by",
        "Mia Chevere\nIvy Mahncke"
    )
    with credit_fade

    $ renpy.pause(2.0, modal=False, hard=True)

    hide screen credit_slide
    with credit_fade

    ############################################################################
    ## Additional Music
    ############################################################################

    show screen credit_slide(
        "Additional Music by",
        "Felix Halaska"
    )
    with credit_fade

    $ renpy.pause(2.0, modal=False, hard=True)

    hide screen credit_slide
    with credit_fade



    ############################################################################
    ## Special Thanks
    ############################################################################

    show screen credit_slide(
        "Thank you to",
        "Rob Martello\n"
        "{size=36}and{/size}\n"
        "Fall 2026 Science Fiction\n"
        "and Historical Context"
    )
    with credit_fade

    $ renpy.pause(2.0, modal=False, hard=True)

    hide screen credit_slide
    with credit_fade


    ############################################################################
    ## Thank You for Playing
    ############################################################################

    show screen credit_slide(
        "Thank you for playing!"
    )
    with credit_fade

    $ renpy.pause(2.0, modal=False, hard=True)

    hide screen credit_slide
    with credit_fade

    stop music fadeout 2.0


    ############################################################################
    ## End
    ############################################################################

    $ renpy.pause(2.0, modal=False, hard=True)

    return
