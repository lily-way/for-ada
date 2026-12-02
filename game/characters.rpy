################################################################################
## Dialogue Blips
################################################################################

define blip_fadeout = 0.05
define blip_volume = 2.5

init python:

    renpy.music.register_channel(
        "blips",
        mixer="sfx",
        loop=False,
        stop_on_mute=True
    )

    def dialogue_blip(event, interact=True, blip=None, blip_delay=0.05, blip_volume_offset=0.0, **kwargs):

        if blip is None:
            return

        if event == "show_done" and interact:

            renpy.music.play(
                [
                    blip,
                    "<silence {}>".format(blip_delay)
                ],
                channel="blips",
                loop=True,
                fadeout=blip_fadeout,
                relative_volume=blip_volume + blip_volume_offset
            )

        elif event in ("slow_done", "interact_done", "end"):

            renpy.music.stop(
                channel="blips",
                fadeout=blip_fadeout
            )
################################################################################
## Character Colors
################################################################################

define cait_color = "#4F6785"
define martin_color = "#AB923A"
define ada_color = "#878C53"
define d9_color = "#AFBABC"
define martins_wife_color = "#7E6799"


################################################################################
## Characters
################################################################################

define cait = Character(
    "Cait",
    who_color=cait_color,
    show_accent_color=cait_color,
    callback=dialogue_blip,
    cb_blip="audio/characters/cait.wav",
    cb_blip_delay=0.01
)

define ada = Character(
    "Ada",
    who_color=ada_color,
    show_accent_color=ada_color,
    callback=dialogue_blip,
    cb_blip="audio/characters/ada.wav",
    cb_blip_delay=0.01
)

define martin = Character(
    "Martin",
    who_color=martin_color,
    show_accent_color=martin_color,
    callback=dialogue_blip,
    cb_blip="audio/characters/martin.wav",
    cb_blip_delay=0.02
)

define d9 = Character(
    "D9",
    who_color=d9_color,
    show_accent_color=d9_color,
    callback=dialogue_blip,
)

define martins_wife = Character(
    "Martin's Wife",
    who_color=martins_wife_color,
    show_accent_color=martins_wife_color,
    callback=dialogue_blip,
    cb_blip="audio/characters/wife.wav",
    cb_blip_delay=0.01,
    cb_blip_volume_offset=0.2
)
define young_cait = Character(
    "Young Cait",
    who_color=cait_color,
    show_accent_color=cait_color,
    callback=dialogue_blip,
    cb_blip="audio/characters/cait.wav",
    cb_blip_delay=0.01
)

define young_ada = Character(
    "Young Ada",
    who_color=ada_color,
    show_accent_color=ada_color,
    callback=dialogue_blip,
    cb_blip="audio/characters/ada.wav",
    cb_blip_delay=0.01
)

define radio = Character(
    "Radio",
    callback=dialogue_blip,
    cb_blip="audio/characters/radio.wav",
    cb_blip_delay=0.01
)
