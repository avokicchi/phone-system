## The phone's styles. All of them are named phone_... (What it changes in
## the game's own styles is at the bottom of phone.rpy.)

#base phone object
style phone_window:
    xfill True
    yfill True
    background phone.ui("phone_base.png")

#shadow that shows when an alert is open
style phone_modal_window:
    xfill True
    yfill True
    background phone.ui("modal.png")

#hacky thing used in the save screen
style phone_sidebar_textbutton is text:
    color "#fff"
    idle_color "#fff"
    hover_color "#ffc83a"

#hacky thing used in the save screen
style phone_sidebar_textbutton_active is text:
    color "#ffc83a"
    idle_color "#ffc83a"
    hover_color "#ffc83a"

style phone_tag_link:
    color "#ffc83a"
    hover_color "#fff"
    size 24

style phone_tag_link_active:
    color "#fff"
    hover_color "#fff"
    size 24

#custom bar attempt
style phone_bar:
    #xmaximum 315 # bar width
    ymaximum 30 # bar height
    left_gutter 5
    right_gutter 5
    left_bar Frame(phone.ui("bar_full.png"), 0, 0)
    right_bar Frame(phone.ui("bar_full.png"), 0, 0)
    hover_left_bar Frame(phone.ui("bar_hover.png"), 0, 0)
    hover_right_bar Frame(phone.ui("bar_hover.png"), 0, 0)
    
    thumb phone.ui("thumb.png")
    thumb_shadow None
    thumb_offset 6

#imagebutton component
style phone_generic_image_button:
    idle_background "#60B4FE"
    hover_background "#ffc83a"

#generic button component
style phone_generic_button:
    idle_background "#60B4FE"
    hover_background "#ffc83a"
    xpadding 15
    ypadding 10

style phone_generic_button_small:
    idle_background "#60B4FE"
    hover_background "#ffc83a"
    xpadding 5
    ypadding 3

style phone_generic_button_small_active:
    idle_background "#ffc83a"
    hover_background "#ffc83a"
    xpadding 5
    ypadding 3

#used as a generic panel, for frame component
style phone_panel:
    background Frame(phone.ui("frame.png"))
    ypadding 10
    xpadding 15

#used as a generic panel, for frame component
style phone_badge:
    background Frame(phone.ui("badge-frame.png"), 23,23,23,23)
    padding (10,10)
    xalign 0.5

style phone_badge_text:
    size 20

#text inside panel
style phone_panel_text:
    color "#fff"
    size 20

#generic label component, in settings for example, or for headers
style phone_menu_label:
    color "#ffc83a"
    selected_color "#fff"

#phone toggle "day x" text
style phone_toggle_info:
    color "#ffc83a"
    size 30
    xoffset 130
    yoffset 20
    outlines [ (absolute(1), "#444", absolute(0), absolute(0)) ]

style phone_day_text:
    color "#000"
    outlines [ (absolute(1), "#fff", absolute(0), absolute(0)) ]

#generic list item component
style phone_list_item:
    background "#444"
    hover_background "#60B4FE"

#generic list item component, when "selected""
style phone_list_item_active:
    background "#60B4FE"
    hover_background "#60B4FE"

#text inside generic list item component
style phone_list_item_text:
    color "#fff"
    size 32

#faked app background when you're in an app. also serves as specifically sized container.
style phone_app_frame:
    xoffset 38
    yoffset 115
    ysize 585
    xsize 337
    background "#000"

#generic text on black background, for instance, settings
style phone_generic_text:
    size 24
    color "#fff"

#the date under "Day 1" on the homescreen
style phone_home_date:
    color "#fff"
    size 22

#faked app background when you're on the homescreen. also serves as specifically sized container.
style phone_app_frame_home:
    xoffset 38
    yoffset 80
    ysize 620
    xsize 337

style phone_messages_message:
    padding (20,20)
    background Frame(phone.ui("phone_received_frame.png"), 23,23,23,23)
    xalign 0.0
    xsize 240

style phone_messages_pending:
    padding (20,20)
    background Frame(phone.ui("phone_pending_frame.png"), 23,23,23,23)
    xalign 0.0
    xsize 240

style phone_messages_message_me:
    padding (20,20)
    background Frame(phone.ui("phone_send_frame.png"), 23,23,23,23)
    xsize 240
    xalign 1.0

style phone_messages_message_text:
    size 16
    color "#333"

style phone_messages_message_datetime:
    xalign 1.0
    size 12
    yoffset -10
    xoffset 10
    color "#777"
    yfill True
