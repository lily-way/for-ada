################################################################################
## Interaction Progress
################################################################################

default progress_open = False
default progress_interactions = None
default highlight_active = False


################################################################################
## Progress Tracking
################################################################################

init python:

    config.tag_zorder["bg"] = -10

    if "interaction_progress_overlay" not in config.overlay_screens:
        config.overlay_screens.append("interaction_progress_overlay")

    if "interaction_highlight_overlay" not in config.overlay_screens:
        config.overlay_screens.append("interaction_highlight_overlay")


    def get_interaction_progress(objects, mandatory):

        unique_interactions = {
            obj.completed
            for obj in objects
            if obj.mandatory == mandatory and getattr(obj, "completed", None)
        }

        completed = sum(
            1 for variable in unique_interactions
            if getattr(renpy.store, variable, False)
        )

        return completed, len(unique_interactions)


    def toggle_progress():

        renpy.store.progress_open = not renpy.store.progress_open


################################################################################
## Interaction Highlight
################################################################################

transform interaction_highlight_flash:

    alpha 0.0

    linear 0.15 alpha 0.4
    pause 0.20
    linear 0.15 alpha 0.0

    pause 0.15

    linear 0.15 alpha 0.4
    pause 0.20
    linear 0.15 alpha 0.0


screen interaction_highlight_overlay():

    layer "master"
    zorder -5

    if progress_interactions is not None and highlight_active:

        fixed:
            xsize 2300
            ysize 1200

            at background_pan

            for interaction in progress_interactions:

                if not interaction.is_completed():

                    add Solid(gui.cursor_mandatory_color if interaction.mandatory else gui.cursor_optional_color):
                        xpos interaction.area[0]
                        ypos interaction.area[1]
                        xsize interaction.area[2]
                        ysize interaction.area[3]

                        at interaction_highlight_flash


################################################################################
## Progress Display
################################################################################

screen interaction_progress_overlay():

    zorder 200

    if highlight_active:

        timer 1.15 action SetVariable("highlight_active", False)

    if progress_interactions is not None:

        key "K_q" action Function(toggle_progress)

        key "K_t" action If(
            not highlight_active,
            SetVariable("highlight_active", True),
            NullAction()
        )

        if progress_open:

            $ mandatory_done, mandatory_total = get_interaction_progress(progress_interactions, True)
            $ optional_done, optional_total = get_interaction_progress(progress_interactions, False)

            frame:
                xalign 0.98
                yalign 0.03

                background "#161616DD"
                padding (20, 15)

                vbox:
                    spacing 10

                    text "Mandatory: [mandatory_done]/[mandatory_total]":
                        color gui.cursor_mandatory_color
                        size 26

                    text "Optional: [optional_done]/[optional_total]":
                        color gui.cursor_optional_color
                        size 26
