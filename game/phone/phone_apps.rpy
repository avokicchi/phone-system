## The phone's apps: contacts, messages, gallery, save and load, settings and
## help. Each is a screen the device (phone_screens.rpy) shows for a section.

## ---- Contacts -------------------------------------------------------------

screen phone_contacts():

    frame:

        style "phone_app_frame"

        vbox:
            use phone_header

            viewport:
                draggable True
                mousewheel True

                vbox:

                    spacing 10

                    null height 20

                    for contact in phone.contacts:

                        if contact.visible:

                            button at phone_slide_in(-1):
                                xfill True
                                ysize 80
                                style "phone_list_item"
                                action NullAction()
                                hbox:
                                    # (the box stays when the button is left
                                    # out, so the rest keeps its place)
                                    fixed:
                                        xysize (80, 80)
                                        if phone.call_button:
                                            imagebutton:
                                                idle phone.ui("icons/phone_small.png")
                                                xpos absolute(264.0)
                                                style "phone_generic_image_button"
                                                xysize (80, 80)
                                                action Function(phone.alert, _("Cell services not available"))
                                                activate_sound "phone/audio/click.ogg"
                                    image phone.contact_icon(contact.name) zoom 0.6 xoffset -75 yoffset 5
                                    text contact.display_name xoffset -60 style "phone_list_item_text" yoffset 13

                    null height 20

    use phone_home_button


## ---- Messages -------------------------------------------------------------

screen phone_messages():

    $ convo = phone.view.convo
    $ waiting = phone.unread_messages(convo) if convo else 0

    frame:

        style "phone_app_frame"

        vbox:
            use phone_header

            hbox:

                xfill True
                yfill True
                ysize 450

                # The contacts, down the left

                frame:

                    xsize 70
                    style "phone_panel"
                    yfill True
                    xpadding 0

                    vbox:

                        for contact in phone.contacts:

                            if contact.visible:

                                $ count = phone.unread_messages(contact.name)

                                button at phone_slide_in(-1):
                                    style ("phone_list_item_active" if convo == contact.name else "phone_list_item")
                                    xfill True
                                    xysize (70, 70)
                                    action Function(phone.open_convo, contact.name)
                                    fixed:
                                        xsize 70
                                        ysize 70
                                        image phone.contact_icon(contact.name) zoom 0.58
                                        if count:
                                            image phone.ui("icons/bell.png") zoom 0.2 xoffset 40 yoffset 20
                                            text "[count]" xalign 0.5 xoffset 32 yoffset 35 size 20 color "#333"
                                    activate_sound "phone/audio/click.ogg"

                # The open conversation

                viewport:
                    yadjustment phone.chat_adjustment
                    draggable True
                    mousewheel True
                    xfill True
                    yfill True

                    vbox:

                        spacing 10

                        null ysize 10

                        for message, date in phone.conversation(convo):

                            if date:
                                frame at phone_slide_in(-1):
                                    style "phone_badge"
                                    xoffset 10
                                    text date style "phone_badge_text"

                            frame at phone_slide_in(-1):

                                if message.pending:
                                    style "phone_messages_pending"
                                elif message.name == phone.me:
                                    style "phone_messages_message_me"
                                else:
                                    style "phone_messages_message"

                                xoffset 10

                                vbox:
                                    text "{size=20}{b}[message.display_name]{/b}{/size} [message.message]" style "phone_messages_message_text"

                                    if message.pending:
                                        hbox:
                                            image "phone_spinner" yalign 0.5
                                            text _("Sending...") size 18 color "#444"

                            text (_("recently") if message.day == phone.day else phone.format_date(message.day)) at phone_slide_in(-1):
                                style "phone_messages_message_datetime"

                            if message.image:
                                button:
                                    image phone.image_path(message.image):
                                        xsize 150
                                        ysize 84
                                        fit "contain"
                                        xalign 0.5
                                        yalign 0.5
                                    padding (0, 0)
                                    xalign 0.5
                                    ysize 88
                                    xsize 240
                                    xoffset 10
                                    background "#444"
                                    hover_background "#60B4FE"
                                    action [ Function(phone.unlock_image, message.image), Show("phone_gallery_fullscreen", img=phone.image_path(message.image)) ]

            # Under it: what's waiting to be read, or somewhere to type

            frame:
                ysize 70
                xfill True

                if not convo:

                    background "#333"

                    text _("Click on a contact to chat") style "phone_generic_text" xalign 0.5 yoffset 15

                elif waiting:

                    style "phone_panel"

                    hbox:
                        yfill True
                        xfill True

                        image phone.ui("icons/bell.png") zoom 0.2

                        text _("[waiting] messages") size 21 yalign 0.5

                        button:
                            text _("Read")
                            style "phone_generic_button_small"
                            xalign 1.0
                            yalign 0.5
                            action Function(phone.read_next)
                            activate_sound "phone/audio/click.ogg"

                elif phone.send_box:

                    background "#fff"

                    use phone_send_box

                else:

                    style "phone_panel"

    use phone_home_button

# It looks like you could answer. You can't.
screen phone_send_box():

    hbox:
        yfill True
        xfill True
        input:
            xfill True
            multiline True
            color "#333"
            size 22
        button:
            image phone.ui("icons/send.png") zoom 0.2 yoffset 10 xoffset 10
            style "phone_generic_image_button"
            xsize 70
            ysize 70
            xalign 1.0
            yoffset -6
            xoffset 6
            action Function(phone.alert, _("Unable to send, try again later"))
            activate_sound "phone/audio/click.ogg"


## ---- Gallery --------------------------------------------------------------

screen phone_gallery():

    $ albums = phone.albums()
    $ pictures = phone.gallery(phone.view.album)
    $ album_rows = (len(albums) + 2) // 3
    $ picture_rows = (len(pictures) + 1) // 2

    frame:

        style "phone_app_frame"

        vbox:
            use phone_header

            label _("Albums") text_style "phone_menu_label"

            grid 3 album_rows:

                xfill True

                for album in albums:

                    textbutton (album or _("All")):
                        text_style ("phone_tag_link_active" if phone.view.album == album else "phone_tag_link")
                        xalign 0.5
                        action SetField(phone.view, "album", album)
                        activate_sound "phone/audio/click.ogg"

            label _("Gallery") text_style "phone_menu_label"

            if pictures:

                viewport:
                    draggable True
                    mousewheel True

                    grid 2 picture_rows:

                        spacing 20

                        for picture in pictures:

                            button:
                                image picture.path:
                                    xsize 150
                                    ysize 84
                                    fit "contain"
                                    xalign 0.5
                                    yalign 0.5
                                padding (0, 0)
                                xsize 150
                                ysize 88
                                background "#444"
                                action Show("phone_gallery_fullscreen", img=picture.path)

    use phone_home_button

# One picture, over the whole screen
screen phone_gallery_fullscreen(img):

    zorder 50
    modal True

    window id "phone_gallery_fullscreen" at phone_fullscreen_appear:

        xpos 0 ypos 0 xanchor 0 yanchor 0

        button:
            xsize config.screen_width
            ysize config.screen_height
            background "#333"
            viewport:
                draggable True
                mousewheel True
                xfill True
                yfill True

                image img:
                    xsize config.screen_width
                    ysize config.screen_height
                    align (0.5, 0.5)
                    fit "cover"

        vbox:
            align (0.95, 0.05)

            button:
                text _("Close")
                action Hide("phone_gallery_fullscreen")
                style "phone_generic_button"

            null ysize 5

            button:
                text _("Set Wallpaper")
                action [ Function(phone.set_wallpaper, img), Function(phone.open_section, "home"), Hide("phone_gallery_fullscreen") ]
                style "phone_generic_button"


## ---- Save and load --------------------------------------------------------
## The same slots as the game's own save and load screens, one column of them.

screen phone_files(saving):

    $ page = phone.view.file_page

    frame:

        style "phone_app_frame"

        vbox:
            use phone_header

            viewport:
                draggable True
                mousewheel True

                hbox:

                    xfill True

                    # The pages, down the left

                    vbox:

                        xsize 50
                        spacing 10

                        null height 20

                        if config.has_autosave:
                            textbutton _("{#auto_page}A"):
                                action SetField(phone.view, "file_page", "auto")
                                text_style ("phone_sidebar_textbutton_active" if page == "auto" else "phone_sidebar_textbutton")

                        if config.has_quicksave:
                            textbutton _("{#quick_page}Q"):
                                action SetField(phone.view, "file_page", "quick")
                                text_style ("phone_sidebar_textbutton_active" if page == "quick" else "phone_sidebar_textbutton")

                        for p in range(1, phone.file_pages + 1):
                            textbutton "[p]":
                                action SetField(phone.view, "file_page", p)
                                text_style ("phone_sidebar_textbutton_active" if page == p else "phone_sidebar_textbutton")

                        null height 20

                    vbox:

                        xalign 0.5
                        yalign 0.5

                        spacing gui.slot_spacing

                        for slot in range(1, phone.file_slots + 1):

                            vbox:

                                button:
                                    if saving:
                                        action FileSave(slot, page=page)
                                    else:
                                        action FileLoad(slot, page=page)
                                    xsize 307
                                    ysize 190
                                    background "#444"
                                    padding (0, 0)

                                    has vbox

                                    add FileScreenshot(slot, page=page) xalign 0.5 fit "contain" xsize 307 ysize 190

                                    text FileSaveName(slot, page=page):
                                        size 15
                                        xalign 0.0
                                        idle_color "#fff"
                                        selected_idle_color "#fff"
                                        selected_hover_color "#ffc83a"

                                    key "save_delete" action FileDelete(slot, page=page)

                                text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot"), page=page):
                                    size 15
                                    xalign 0.0
                                    idle_color "#fff"
                                    selected_idle_color "#fff"
                                    selected_hover_color "#ffc83a"

    use phone_home_button


## ---- Settings -------------------------------------------------------------

screen phone_settings():

    frame:

        style "phone_app_frame"

        vbox:
            use phone_header
            xfill True

            viewport:
                draggable True
                mousewheel True
                xfill True

                vbox:

                    label phone.profile_title text_style "phone_menu_label"

                    hbox:
                        image phone.contact_icon(phone.me)
                        text phone.my_name style "phone_list_item_text" xoffset 10 yoffset 13

                    if renpy.variant("pc") or renpy.variant("web"):

                        vbox:
                            style_prefix "radio"
                            label _("Display") text_style "phone_menu_label"
                            textbutton _("Window") action Preference("display", "window") text_style "phone_generic_text" text_size 32
                            textbutton _("Fullscreen") action Preference("display", "fullscreen") text_style "phone_generic_text" text_size 32

                        vbox:
                            style_prefix "check"
                            label _("Skip") text_style "phone_menu_label"
                            textbutton _("Unseen Text") action Preference("skip", "toggle") text_style "phone_generic_text" text_size 32
                            textbutton _("After Choices") action Preference("after choices", "toggle") text_style "phone_generic_text" text_size 32
                            textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle")) text_style "phone_generic_text" text_size 32

                    null height (4 * gui.pref_spacing)

                    vbox:

                        label _("Text Speed") text_style "phone_menu_label"

                        bar value Preference("text speed") style "phone_bar"

                        label _("Auto-Forward Time") text_style "phone_menu_label"

                        bar value Preference("auto-forward time") style "phone_bar"

                    vbox:

                        if config.has_music:
                            label _("Music Volume") text_style "phone_menu_label"

                            hbox:
                                bar value Preference("music volume") style "phone_bar"

                        if config.has_sound:

                            label _("Sound Volume") text_style "phone_menu_label"

                            hbox:
                                bar value Preference("sound volume") style "phone_bar"

                                if config.sample_sound:
                                    textbutton _("Test") action Play("sound", config.sample_sound)

                        if config.has_voice:
                            label _("Voice Volume") text_style "phone_menu_label"

                            hbox:
                                bar value Preference("voice volume") style "phone_bar"

                                if config.sample_voice:
                                    textbutton _("Test") action Play("voice", config.sample_voice)

                        if config.has_music or config.has_sound or config.has_voice:
                            null height gui.pref_spacing

                            textbutton _("Mute All"):
                                action Preference("all mute", "toggle")
                                style "mute_all_button"
                                text_style "phone_generic_text"
                                text_size 32
                                xalign 0.5

    use phone_home_button


## ---- Help -----------------------------------------------------------------

screen phone_help():

    $ device = phone.view.help_device

    frame:

        style "phone_app_frame"

        vbox:
            use phone_header

            viewport:
                draggable True
                mousewheel True
                style_prefix "phone_help"

                vbox:
                    spacing 15

                    vbox:

                        textbutton _("Keyboard"):
                            action SetField(phone.view, "help_device", "keyboard")
                            text_style "phone_menu_label"
                        textbutton _("Mouse"):
                            action SetField(phone.view, "help_device", "mouse")
                            text_style "phone_menu_label"

                        if GamepadExists():
                            textbutton _("Gamepad"):
                                action SetField(phone.view, "help_device", "gamepad")
                                text_style "phone_menu_label"

                    if device == "keyboard":
                        use phone_keyboard_help
                    elif device == "mouse":
                        use phone_mouse_help
                    elif device == "gamepad":
                        use phone_gamepad_help

    use phone_home_button

screen phone_keyboard_help():

    text "{b}" + _("Enter") + "{/b}: " + _("Advances dialogue and activates the interface.") style "phone_generic_text"
    text "{b}" + _("Space") + "{/b}: " + _("Advances dialogue without selecting choices.") style "phone_generic_text"
    text "{b}" + _("Arrow Keys") + "{/b}: " + _("Navigate the interface.") style "phone_generic_text"
    if not phone.replace_game_menu:
        text "{b}" + _("Escape") + "{/b}: " + _("Accesses the game menu.") style "phone_generic_text"
    text "{b}" + _("Ctrl") + "{/b}: " + _("Skips dialogue while held down.") style "phone_generic_text"
    text "{b}" + _("Tab") + "{/b}: " + _("Toggles dialogue skipping.") style "phone_generic_text"
    text "{b}" + _("Page Up") + "{/b}: " + _("Rolls back to earlier dialogue.") style "phone_generic_text"
    text "{b}" + _("Page Down") + "{/b}: " + _("Rolls forward to later dialogue.") style "phone_generic_text"
    text "{b}" + "H" + "{/b}: " + _("Hides the user interface.") style "phone_generic_text"
    text "{b}" + "S" + "{/b}: " + _("Takes a screenshot.") style "phone_generic_text"
    text "{b}" + "V" + "{/b}: " + _("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.") style "phone_generic_text"
    text "{b}" + "Shift+A" + "{/b}: " + _("Opens the accessibility menu.") style "phone_generic_text"

screen phone_mouse_help():

    text "{b}" + _("Left Click") + "{/b}: " + _("Advances dialogue and activates the interface.") style "phone_generic_text"
    text "{b}" + _("Middle Click") + "{/b}: " + _("Hides the user interface.") style "phone_generic_text"
    if not phone.replace_game_menu:
        text "{b}" + _("Right Click") + "{/b}: " + _("Accesses the game menu.") style "phone_generic_text"
    if not phone.wheel_scrolls_only:
        text "{b}" + _("Mouse Wheel Up") + "{/b}: " + _("Rolls back to earlier dialogue.") style "phone_generic_text"
        text "{b}" + _("Mouse Wheel Down") + "{/b}: " + _("Rolls forward to later dialogue.") style "phone_generic_text"

screen phone_gamepad_help():

    text "{b}" + _("Right Trigger\nA/Bottom Button") + "{/b}: " + _("Advances dialogue and activates the interface.") style "phone_generic_text"
    text "{b}" + _("Left Trigger\nLeft Shoulder") + "{/b}: " + _("Rolls back to earlier dialogue.") style "phone_generic_text"
    text "{b}" + _("Right Shoulder") + "{/b}: " + _("Rolls forward to later dialogue.") style "phone_generic_text"
    text "{b}" + _("D-Pad, Sticks") + "{/b}: " + _("Navigate the interface.") style "phone_generic_text"
    if not phone.replace_game_menu:
        text "{b}" + _("Start, Guide, B/Right Button") + "{/b}: " + _("Accesses the game menu.") style "phone_generic_text"
    text "{b}" + _("Y/Top Button") + "{/b}: " + _("Hides the user interface.") style "phone_generic_text"

    textbutton _("Calibrate") action [ Function(phone.close), GamepadCalibrate() ] xalign 0.5
