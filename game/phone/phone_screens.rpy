## The phone itself: the button that takes it out, the device with its home
## screen, the "Notice" box, the day transition and the quick menu. The apps
## are in phone_apps.rpy. The first four are overlay screens, always there
## during the game.

## ---- Transforms and pictures ----------------------------------------------

transform phone_appear:
    on start:
        alpha 0.0
        yoffset 50
        parallel:
            ease 0.5 alpha 1.0
        parallel:
            easein_back 0.5 yoffset 0
    on hide:
        alpha 1.0
        yoffset 0
        parallel:
            ease 0.5 alpha 0.0
        parallel:
            easeout_back 0.5 yoffset 50

transform phone_fade:
    on start:
        alpha 0.0
        ease 2 alpha 1.0
    on hide:
        alpha 1.0
        ease 2 alpha 0.0

# Slides in from the left (-1) or the right (1)
transform phone_slide_in(direction):
    on start:
        alpha 0.0
        xoffset 50 * direction
        parallel:
            ease 0.5 alpha 1.0
        parallel:
            easein_back 0.5 xoffset 0

transform phone_fullscreen_appear:
    on start:
        alpha 0.0
        ease 0.5 alpha 1.0
    on hide:
        alpha 1.0
        ease 0.5 alpha 0.0

# One firefly: at (x, y) of the screen, `z` its zoom. It wanders `w` pixels
# across and `h` down and back, in `xt` and `yt` seconds each way, and after
# `wait` seconds it glows for `glow` seconds, then stays dark for `dark`.
transform phone_firefly(x, y, z, w, h, xt, yt, glow, dark, wait):
    subpixel True
    pos (x, y)
    anchor (0.5, 0.5)
    zoom z
    alpha 0.0
    parallel:
        pause wait
        block:
            ease glow * 0.3 alpha 1.0
            pause glow * 0.4
            ease glow * 0.3 alpha 0.0
            pause dark
            repeat
    parallel:
        ease xt xoffset w
        ease xt xoffset 0
        repeat
    parallel:
        ease yt yoffset h
        ease yt yoffset 0
        repeat

# What moves over the day transition (phone.day_effects): many small
# fireflies far off, and a few large ones up close
image phone_day_fireflies = Fixed(
    phone.fireflies(45, (0.15, 0.3), (40, 90), seed=1),
    phone.fireflies(3, (0.7, 1.0), (120, 300), seed=2))

transform phone_day_snow_fade:
    block:
        choice:
            zoom 1.2
        choice:
            zoom 0.7
        choice:
            zoom 0.2
        choice:
            zoom 0.4
    block:
        choice:
            linear 2.0 alpha 0.0
        choice:
            linear 4.0 alpha 0.0
        choice:
            linear 8.0 alpha 0.0

# The other effect that comes with the phone: flakes drifting up the screen
image phone_day_snow = SnowBlossom(At("phone/misc/snowflake.png", phone_day_snow_fade), border=150, count=500, start=0.00000000001, fast=False, yspeed=(-200, -40), xspeed=(-200, 200), horizontal=False)

image phone_spinner:
    "phone/spinning/frame_00.gif"
    0.1
    "phone/spinning/frame_01.gif"
    0.1
    "phone/spinning/frame_02.gif"
    0.1
    "phone/spinning/frame_03.gif"
    0.1
    "phone/spinning/frame_04.gif"
    0.1
    "phone/spinning/frame_05.gif"
    0.1
    "phone/spinning/frame_06.gif"
    0.1
    "phone/spinning/frame_07.gif"
    0.1
    "phone/spinning/frame_08.gif"
    0.1
    "phone/spinning/frame_09.gif"
    0.1
    repeat


## ---- The button -----------------------------------------------------------

screen phone_button():

    zorder 0

    if phone.enabled:

        $ unread = phone.unread()

        fixed:
            xpos 5
            ypos 5
            xysize (200, 200)
            imagebutton:
                sensitive not phone.view.is_open
                idle "phone/ui/pawsung.png"
                hover "phone/ui/pawsung_hover.png"
                action [ FileTakeScreenshot(), Function(phone.open) ]
                xysize (200, 200)
            if unread > 0:
                image "phone/ui/icons/bell.png" zoom 0.2 xoffset 80 yoffset 60
                text "[unread]" xoffset 6 yoffset 72 color "#333" size 22 xalign 0.5
        if not phone.view.is_open:
            text _("{b}Day [phone.day]{/b}") style "phone_toggle_info"

    elif phone.replace_game_menu and phone.show_quick_menu:

        # Without a phone there's no way to the main menu, so here's one.
        # It leaves with the quick menu: during the day transition, or when
        # the game wants a clean screen (phone.show_quick_menu = False).
        textbutton _("Main menu"):
            text_style "phone_tag_link"
            action MainMenu()
            activate_sound "phone/audio/click.ogg"
            text_size 26
            text_outlines [ (absolute(1), "#444", absolute(0), absolute(0)) ]


## ---- The device -----------------------------------------------------------

# Swallows clicks on the phone, so they don't move the story on.
screen phone_input_blocker():

    button:
        xsize 420
        ysize 780
        background "phone/ui/input-block.png"
        action NullAction()

screen phone_device():

    zorder 25
    modal False

    if phone.enabled and phone.view.is_open:

        use phone_input_blocker

        window id "phone_device" at phone_appear:

            style_prefix "phone"

            xpos 0 ypos 0 xanchor 0 yanchor 0

            fixed:

                xmaximum 315

                if phone.view.section == "home":
                    use phone_home
                elif phone.view.section == "contacts":
                    use phone_contacts
                elif phone.view.section == "messages":
                    use phone_messages
                elif phone.view.section == "load":
                    use phone_files(False)
                elif phone.view.section == "save":
                    use phone_files(True)
                elif phone.view.section == "help":
                    use phone_help
                elif phone.view.section == "gallery":
                    use phone_gallery
                elif phone.view.section == "settings":
                    use phone_settings
                else:

                    frame:
                        style "phone_app_frame"

                        vbox:
                            use phone_header
                            null height 20
                            text _("Page placeholder")

                    use phone_home_button

                use phone_status_bar

# The name of the open app, across the top
screen phone_header():

    frame:
        style "phone_panel"
        xfill True

        text phone.view.section:
            xalign 0.5
            style "phone_menu_label"

# The round button under the screen: back to the home screen
screen phone_home_button():

    imagebutton:
        idle "phone/ui/phone_controls_home.png"
        hover "phone/ui/phone_controls_home_hover.png"

        xpos absolute(165.0)
        ypos absolute(685.0)
        action Function(phone.open_section, "home")
        activate_sound "phone/audio/click.ogg"

screen phone_status_bar():

    hbox:
        ysize 32
        ypos absolute(85.0)
        xpos absolute(40.0)
        xfill True

        text phone.carrier size 22 xoffset 5

    image "phone/ui/icons/network.png" zoom 0.1 xpos absolute(290.0) ypos absolute(85.0)
    image "phone/ui/icons/wifi.png" zoom 0.1 xpos absolute(320.0) ypos absolute(85.0)
    image "phone/ui/icons/battery.png" zoom 0.1 xpos absolute(350.0) ypos absolute(85.0)


## ---- The home screen ------------------------------------------------------

# An app's icon. `count` puts a bell with a number on it.
screen phone_app_icon(name, act, count=0):

    fixed:
        xsize 92
        ysize 109
        imagebutton:
            idle "phone/ui/app/icon_" + name + ".png"
            hover "phone/ui/app-hover/icon_" + name + ".png"
            action act
            activate_sound "phone/audio/click.ogg"
        if count > 0:
            image "phone/ui/icons/bell.png" zoom 0.2 xoffset 60 yoffset 35
            text "[count]" xoffset 40 yoffset 48 xalign 0.5 size 22 color "#333"

screen phone_home():

    frame:

        style "phone_app_frame_home"
        background phone.wallpaper_image()

        vbox:
            yoffset 50

            text _("{b}Day [phone.day]{/b}") xalign 0.5 style "phone_menu_label" outlines [ (absolute(1), "#444", absolute(0), absolute(0)) ]
            text phone.format_date() xalign 0.5 color "#fff" size 22

            grid 3 4:

                spacing 10
                xfill True
                yoffset 30
                xoffset 10

                use phone_app_icon("settings", Function(phone.open_section, "settings"))
                use phone_app_icon("save", Function(phone.open_section, "save"))
                use phone_app_icon("load", Function(phone.open_section, "load"))
                use phone_app_icon("help", [ Function(phone.open_section, "help"), SetField(phone.view, "help_device", "keyboard") ])
                use phone_app_icon("messages", Function(phone.open_section, "messages"), phone.unread_messages())
                use phone_app_icon("news", Function(phone.alert, _("News service not available")))
                use phone_app_icon("gallery", Function(phone.open_section, "gallery"), phone.unread_images())
                use phone_app_icon("contacts", Function(phone.open_section, "contacts"), phone.unread_contacts())
                use phone_app_icon("power", MainMenu())

    # Here the round button puts the phone away
    imagebutton:
        idle "phone/ui/phone_controls_home.png"
        hover "phone/ui/phone_controls_home_hover.png"

        xpos absolute(165.0)
        ypos absolute(685.0)
        action Function(phone.close)


## ---- The "Notice" box -----------------------------------------------------

screen phone_alert():

    zorder 30

    if phone.enabled and phone.view.is_open and phone.view.alert:

        window id "phone_modal" at phone_appear:

            xpos 0 ypos 0 xanchor 0 yanchor 0

            style_prefix "phone_modal"
            fixed:

                xysize (400, 800)

                frame:
                    style "phone_panel"
                    xalign 0.5
                    yalign 0.5

                    vbox:
                        spacing 15

                        text _("Notice") xalign 0.5 style "phone_menu_label"
                        text phone.view.alert style "phone_panel_text"

                        button:
                            style "phone_generic_button"
                            text _("Ok")
                            xalign 0.5
                            action Function(phone.alert, "")
                            activate_sound "phone/audio/click.ogg"


## ---- The day transition ---------------------------------------------------

screen phone_new_day():

    if phone.view.new_day:

        frame at phone_fade:

            background (phone.day_image or phone.day_backdrop)

            vbox:
                xpos 50
                ypos 50

                spacing 10

                text _("Day [phone.day]") size 60 style "phone_day_text"

                if phone.day_subtext:
                    text "“[phone.day_subtext]”" size 32 color "#000"


## ---- The quick menu -------------------------------------------------------
## Shown in place of the game's own quick_menu screen, unless
## phone.replace_quick_menu is False: its Back puts the phone away, and what
## the phone has as apps (save, load, settings) is left out.

screen phone_quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

    if phone.show_quick_menu:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Back") action Function(phone.rollback)
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Q.Save") action QuickSave()
            textbutton _("Q.Load") action QuickLoad()
