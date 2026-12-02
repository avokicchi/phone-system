## A phone for Ren'Py: contacts, messages, a gallery, and the game's own save,
## load and settings pages as apps. This file holds the settings, the state
## and everything a game calls; the screens are in phone_screens.rpy and
## phone_apps.rpy, the styles in phone_styles.rpy.
##
## Everything here lives in the "phone" store, so from a game it's
## phone.enable(), phone.add_message(...) and so on.

init -10 python in phone:

    import datetime
    import store
    from store import NoRollback

    ## ---- Settings ---------------------------------------------------------
    ## Change any of these from your own game with a define, for example:
    ##     define phone.me = "alex"

    # The player: the id messages are sent under, the name on the settings
    # page, the network's name in the status bar, and the heading over the
    # player's name on the settings page.
    me = "player"
    my_name = "Player"
    carrier = "furizon"
    profile_title = _("Pawsung Profile")

    # The calendar date of game day 1 (year-month-day), and how dates are
    # shown (Python's strftime).
    base_date = "3802-07-03"
    pretty_date_format = "%d %B, %Y"

    # The apps on the home screen, in order. Leave some out for a simpler
    # device: define phone.apps = [ "messages", "contacts" ]. (Without
    # "save", "load" and "settings" the player needs the game menu: see
    # replace_game_menu below.) An app's icon is ui/app/icon_<name>.png.
    apps = [ "settings", "save", "load", "help", "messages", "news", "gallery", "contacts", "power" ]

    # The parts that make it a phone: the network's name and the signal and
    # battery icons across the top, the call button beside each contact, and
    # the box in Messages that looks like you could type in it.
    status_bar = True
    call_button = True
    send_box = True

    # A function for a calendar of your own: it's given a game day and
    # returns the text to show for it, in place of base_date and
    # pretty_date_format. For the home screen's date it's given None.
    day_text = None

    # The folder of the phone's own pictures: its body, its button, the
    # frames, the app icons. For another look, copy the folder into your
    # game, redraw what's in it under the same names and sizes, and point
    # this at it. Colours and fonts are in the phone_... styles
    # (phone_styles.rpy), which a game changes with style statements of its
    # own under "init offset = 1". (A game whose gui doesn't call gui.init()
    # has to set this in an "init -1" block, to be ahead of the styles.)
    ui_dir = "phone/ui/"

    # Where pictures are found: {id} is a contact's or an image's id.
    contact_icon_path = "phone/ui/icon_{id}.png"
    album_path = "phone/album/{id}.jpg"

    # The wallpaper until the player picks one, and the size it's cut to.
    default_wallpaper = "phone/ui/wallpaper.jpg"
    wallpaper_size = (337, 620)

    # Sounds: a file name in audio_dir, or a full path (anything with a "/").
    # None is silence.
    audio_dir = "phone/audio/"
    open_sound = "unlock.ogg"
    close_sound = "lock.ogg"
    message_sound = "notification.ogg"
    day_sound = "newday.ogg"

    # The picture behind "Day 2" when set_day() isn't given one, and what
    # moves over it: the names of images, shown while the transition lasts.
    # "phone_day_fireflies" and "phone_day_snow" come with the phone; the
    # game's own particles can go here, or [ ] for nothing.
    day_backdrop = "phone/misc/newday.jpg"
    day_effects = [ "phone_day_fireflies" ]

    # The save and load apps: slots on a page, and numbered pages.
    file_slots = 6
    file_pages = 4

    # Notifications: [who] is a contact's name, [title] an image's.
    received_message = _("You received a message from \"[who]\".")
    sent_message = _("You sent a message to \"[who]\".")
    contact_unlocked_message = _("A contact named \"[who]\" was unlocked.")
    image_unlocked_message = _("An image titled \"[title]\" was unlocked in your gallery.")


    ## ---- What it changes in your game -------------------------------------
    ## The phone is made to stand in for the game menu. Each of these is
    ## something it changes outside itself; set one to False to keep the
    ## game's own.

    # Escape and right click don't open the game menu: the phone has its
    # pages as apps. While there's no phone yet, a "Main menu" link shows
    # in its place.
    replace_game_menu = True

    # The phone's quick menu takes the place of the game's quick_menu
    # screen: its Back puts the phone away first, and it leaves out what
    # the phone has as apps.
    replace_quick_menu = True

    # The mouse wheel doesn't roll back, so that scrolling the phone can't
    # take the story with it. Page Up and the quick menu's Back still do.
    wheel_scrolls_only = True

    # Save thumbnails are made the size of the phone's slots. None keeps the
    # game's size, and the slots show them scaled to fit.
    thumbnail_size = (307, 190)

    # The game's "Are you sure?" dialogs get the phone's dark panel and
    # white text, and the names of save slots a dark colour.
    style_dialogs = True

    # Notifications show stacked, several at once (phone_notify.rpy), in
    # place of Ren'Py's own one-at-a-time notify screen. This changes every
    # renpy.notify() in the game.
    stack_notifications = True

    # A day transition fades the music out.
    day_stops_music = True


    ## ---- What's on the screen ---------------------------------------------

    class View(NoRollback):
        """Which part of the phone the player is looking at. It isn't rolled
        back with the story, and a loaded game starts with the phone closed."""

        def __init__(self):
            self.reset()

        def reset(self):
            self.is_open = False
            self.section = "home"       # the app that's open
            self.convo = ""             # the conversation open in Messages
            self.album = ""             # the tag the gallery is showing ("" is all)
            self.file_page = 1          # the page of the save and load apps
            self.help_device = "keyboard"
            self.alert = ""             # the text of the "Notice" box, if it's up
            self.new_day = False        # the day transition is showing

    # Where the open conversation is scrolled to.
    chat_adjustment = store.ui.adjustment()

    def ui(name):
        """The path of one of the phone's own pictures (phone.ui_dir)."""
        return ui_dir + name

    def app_action(name):
        """What an app's icon on the home screen does."""
        if name == "help":
            return [ store.Function(open_section, "help"), store.SetField(view, "help_device", "keyboard") ]
        if name == "news":
            return store.Function(alert, _("News service not available"))
        if name == "power":
            return store.MainMenu()
        return store.Function(open_section, name)

    def app_count(name):
        """The number on an app's bell."""
        return unread(name) if name in ("messages", "contacts", "gallery") else 0

    def sound_path(name):
        return name if "/" in name else audio_dir + name

    def play(name):
        if name:
            renpy.play(sound_path(name), channel="sound")

    def tell(message, **words):
        message = renpy.translate_string(message)
        for k in words:
            message = message.replace("[" + k + "]", renpy.translate_string(words[k]))
        renpy.notify(message)

    def enable():
        """Shows the phone's button. Until this is called there's no phone."""
        global enabled
        enabled = True

    def disable():
        global enabled
        enabled = False
        view.is_open = False

    def open():
        if not view.is_open:
            play(open_sound)
            view.is_open = True

    def close():
        if view.is_open:
            play(close_sound)
            # It's an overlay screen, so it comes back after its hide
            # animation, and by then there's nothing in it.
            renpy.hide_screen("phone_device")
            view.is_open = False

    def open_section(section):
        """Opens an app by name: "home", "messages", "contacts", "gallery",
        "save", "load", "settings" or "help"."""
        if section == "home":
            view.convo = ""
        elif section == "messages":
            open_convo("")
        elif section == "gallery":
            view.album = ""
            mark_images_read()
        elif section in ("save", "load"):
            view.file_page = 1
        elif section == "contacts":
            mark_contacts_read()
        view.section = section

    def alert(message=""):
        """Puts up a "Notice" box on the phone; no message takes it down."""
        view.alert = message

    def rollback():
        """The quick menu's Back: puts the phone away first."""
        close()
        renpy.rollback()

    def after_load():
        view.reset()


    ## ---- Days -------------------------------------------------------------

    def _today():
        return day

    def date(d=None):
        """The calendar date of a game day, today's if left out. Day 1 is
        base_date; 0 and below are the days before the story began."""
        if d is None:
            d = _today()
        return datetime.datetime.strptime(base_date, "%Y-%m-%d").date() + datetime.timedelta(days=d - 1)

    def format_date(d=None, format=None):
        """The same as text: "03 July, 3802", or in a strftime format. A
        game with a calendar of its own writes it itself (phone.day_text)."""
        if day_text is not None:
            return day_text(d)
        return date(d).strftime(format or pretty_date_format)

    def set_day(new_day, subtext="", image=None):
        """Moves the game to a day, with a full-screen "Day 2" the player
        clicks away. `subtext` is the line under it, `image` a backdrop
        other than phone.day_backdrop."""
        global day, day_subtext, day_image, enabled, show_quick_menu

        day = new_day
        day_subtext = subtext
        day_image = image

        # Everything of ours leaves the screen while it shows, and the bag
        # of the inventory (the "inventory" folder), if the game has one.
        had_phone = enabled
        enabled = False
        view.is_open = False
        show_quick_menu = False
        game_quick_menu = getattr(store, "quick_menu", None)
        if game_quick_menu is True:
            store.quick_menu = False
        bag = getattr(getattr(store, "inventory", None), "bag", None)
        if bag is not None:
            had_bag = bag.enabled
            bag.enabled = False

        store._window_hide()
        if day_stops_music:
            renpy.music.stop("music", 3)
        play(day_sound)

        renpy.suspend_rollback(True)
        view.new_day = True
        effects = list(day_effects)
        for i in effects:
            renpy.show(i, layer="screens", zorder=5000)
        renpy.pause(2, hard=True)
        renpy.pause()
        for i in effects:
            renpy.hide(i, layer="screens")
        renpy.hide_screen("phone_new_day")
        view.new_day = False
        renpy.suspend_rollback(False)

        if bag is not None:
            bag.enabled = had_bag
        show_quick_menu = True
        if game_quick_menu is True:
            store.quick_menu = True
        enabled = had_phone


    def fireflies(amount, size, drift, seed=0, image="phone/misc/firefly.png"):
        """A screenful of fireflies: dots that glow up and die down where
        they are, wandering a little. `size` is their zoom and `drift` how
        far they wander in pixels, each as (least, most). The same `seed`
        gives the same fireflies."""
        import random
        r = random.Random(seed)
        rv = store.Fixed()
        for i in range(amount):
            rv.add(store.At(image, store.phone_firefly(
                r.random(), r.random(), r.uniform(*size),
                r.uniform(*drift) * r.choice((-1, 1)), r.uniform(*drift) * r.choice((-1, 1)),
                r.uniform(4, 7), r.uniform(4, 7),
                r.uniform(1.5, 3.0), r.uniform(0.5, 3.5), r.uniform(0, 4))))
        return rv


    ## ---- Contacts ---------------------------------------------------------

    class Contact(object):
        def __init__(self, display_name, name, visible=True, is_read=True):
            self.display_name = display_name
            self.name = name            # the id: lower case, no spaces
            self.visible = visible
            self.is_read = is_read      # False puts a bell on the Contacts app

    def contact(name):
        for c in contacts:
            if c.name == name:
                return c
        return None

    def contact_icon(name):
        return contact_icon_path.format(id=name)

    def add_contact(display_name, name, create_hidden=False):
        """Adds a contact. Its picture is phone.contact_icon_path, so
        phone/ui/icon_<name>.png. A hidden one waits for unlock_contact()."""
        contacts.append(Contact(display_name, name, not create_hidden, not create_hidden))

    def unlock_contact(name, is_read=False):
        """Shows a hidden contact and tells the player. With `is_read` it
        puts no bell on the Contacts app."""
        c = contact(name)
        if c is None:
            return
        c.visible = True
        c.is_read = is_read or "contacts" not in apps or (view.is_open and view.section == "contacts")
        tell(contact_unlocked_message, who=c.display_name)

    def unread_contacts():
        return len([c for c in contacts if c.visible and not c.is_read])

    def mark_contacts_read():
        for c in contacts:
            c.is_read = True


    ## ---- Messages ---------------------------------------------------------

    class Message(object):
        def __init__(self, display_name, name, convo, message, day, blocking, is_read, advance_dialogue, pending, image):
            self.display_name = display_name
            self.name = name            # who sent it: a contact's id, or phone.me
            self.convo = convo          # the conversation it's in: a contact's id
            self.message = message
            self.day = day              # the game day it was sent
            self.blocking = blocking
            self.is_read = is_read
            self.advance_dialogue = advance_dialogue
            self.pending = pending      # shown as still sending
            self.image = image          # the id of an attached picture

    def add_message(display_name, name, convo, message, day=None, blocking=False, advance_dialogue=False,
            pending=False, image=None, notification=True, notification_sound=True):
        """Sends a message: from `name` (shown as `display_name`) in the
        conversation with the contact `convo`.

        `day`
            A game day, for a message from the past: phone.add_message(...,
            day=-14). It arrives already read. Left out, the message is
            sent now and the player has to read it.
        `blocking`
            phone.block_until_no_notifications() waits for it to be read.
        `advance_dialogue`
            Reading it moves the story on, as a click would.
        `pending`
            Shown with a "Sending..." spinner.
        `image`
            The id of a picture to attach (phone.album_path).
        `notification`, `notification_sound`
            False to send it quietly.
        """
        is_read = day is not None and not blocking
        if day is None:
            day = _today()
        messages.append(Message(display_name, name, convo, message, day, blocking, is_read, advance_dialogue, pending, image))

        if view.convo == convo:
            chat_adjustment.value = float("inf")
        elif not is_read and notification:
            if name != me:
                tell(received_message, who=display_name)
            else:
                c = contact(convo)
                tell(sent_message, who=c.display_name if c else convo)
        if not is_read and notification_sound:
            play(message_sound)

    def unread_messages(convo=None):
        """How many messages wait to be read, in one conversation or in all."""
        return len([m for m in messages if not m.is_read and (convo is None or m.convo == convo)])

    def blocking_messages():
        return len([m for m in messages if not m.is_read and m.blocking])

    def open_convo(convo):
        view.convo = convo
        chat_adjustment.value = float("inf")

    def read_next():
        """The Read button: shows the next waiting message of the open
        conversation."""
        for m in messages:
            if m.convo == view.convo and not m.is_read:
                m.is_read = True
                chat_adjustment.value = float("inf")
                if m.advance_dialogue:
                    renpy.end_interaction(True)
                return

    def conversation(convo):
        """The messages of a conversation the player has read, each with the
        date to print above it: (message, date or None). A date comes above
        the first message of each day."""
        rv = []
        last = None
        for m in messages:
            if m.convo == convo and m.is_read:
                rv.append((m, format_date(m.day) if m.day != last else None))
                last = m.day
        return rv


    ## ---- Gallery ----------------------------------------------------------

    class Picture(object):
        def __init__(self, id, title, tags, is_read=False, unlocked=False):
            self.id = id
            self.title = title
            self.tags = tags            # a list: the albums it's in
            self.is_read = is_read      # False puts a bell on the Gallery app
            self.unlocked = unlocked

        @property
        def path(self):
            return image_path(self.id)

    def image_path(id):
        return album_path.format(id=id)

    def picture(id):
        for p in images:
            if p.id == id:
                return p
        return None

    def add_image(id, title, tags, is_read=False, unlocked=False):
        """Adds a picture to the gallery: phone.album_path, so
        phone/album/<id>.jpg. `tags` are separated by spaces, and each is an
        album. It's locked (not shown) unless `unlocked`."""
        images.append(Picture(id, title, tags.split(), is_read, unlocked))

    def unlock_image(id):
        """Shows a locked picture, as the newest, and tells the player."""
        p = picture(id)
        if p is None or p.unlocked:
            return
        p.unlocked = True
        images.remove(p)
        images.insert(0, p)
        if "gallery" not in apps or (view.is_open and view.section == "gallery"):
            p.is_read = True
        else:
            tell(image_unlocked_message, title=p.title)

    def unread_images():
        return len([p for p in images if p.unlocked and not p.is_read])

    def mark_images_read():
        for p in images:
            if p.unlocked:
                p.is_read = True

    def albums():
        """The tags of the unlocked pictures. "" comes first: all of them."""
        return [""] + sorted(set([t for p in images if p.unlocked for t in p.tags]))

    def gallery(tag=""):
        """The unlocked pictures, of one album or of all."""
        return [p for p in images if p.unlocked and (not tag or tag in p.tags)]

    def set_wallpaper(path):
        global wallpaper
        wallpaper = path

    _image_sizes = {}

    def wallpaper_image():
        """The wallpaper, cut from its middle to the size of the home screen."""
        path = wallpaper or default_wallpaper
        if path not in _image_sizes:
            _image_sizes[path] = renpy.image_size(path)
        w, h = _image_sizes[path]
        tw, th = wallpaper_size
        if w * th > h * tw:
            cw = int(round(h * tw / float(th)))
            crop = ((w - cw) // 2, 0, cw, h)
        else:
            ch = int(round(w * th / float(tw)))
            crop = (0, (h - ch) // 2, w, ch)
        return store.Transform(path, crop=crop, xysize=wallpaper_size)


    ## ---- Waiting for the player -------------------------------------------

    def unread(category=None):
        """How many things wait to be seen: "messages", "contacts",
        "gallery", or all three. An app the phone doesn't have (phone.apps)
        has nothing waiting."""
        if category is None:
            return unread("messages") + unread("contacts") + unread("gallery")
        if category not in apps:
            return 0
        if category == "messages":
            return unread_messages()
        if category == "contacts":
            return unread_contacts()
        return unread_images()

    def block_until_no_notifications(message=None, category="messages"):
        """Holds the story until the player has looked at what's new on the
        phone, repeating `message` at every click.

        `category`
            "messages" waits for the messages sent with blocking=True,
            "contacts" and "gallery" for everything new in those apps, and
            "inventory" for the new items in the inventory's bag.
        """
        def waiting():
            if category == "messages":
                return blocking_messages()
            if category == "inventory":
                bag = getattr(getattr(store, "inventory", None), "bag", None)
                return bag.unseen_count if bag is not None else 0
            return unread(category)

        if not waiting():
            return

        # No skipping past it, and the reminder stays out of the history.
        # These two are saved and rolled back, so going back out of here, or
        # loading another game, leaves nothing switched off.
        was_skipping = store._skipping
        was_history = store._history
        store._skipping = False
        store._history = False
        renpy.config.skipping = None
        renpy.suspend_rollback(True)

        while waiting():
            if message is not None:
                store.narrator(message)
            else:
                renpy.pause()

        renpy.suspend_rollback(False)
        store._skipping = was_skipping
        store._history = was_history


## ---- The state ------------------------------------------------------------
## Saved, loaded and rolled back with the game.

# Whether there's a phone at all: phone.enable()
default phone.enabled = False

# The game day, and what the last set_day() showed
default phone.day = 1
default phone.day_subtext = ""
default phone.day_image = None

default phone.contacts = []
default phone.messages = []
default phone.images = []

# The picture the player chose as wallpaper: a path, or None for the default
default phone.wallpaper = None

# False hides the phone's quick menu and the "Main menu" link (the day
# transition does)
default phone.show_quick_menu = True

default phone.view = phone.View()


## ---- What it changes in the game ------------------------------------------
## The phone stands in for the game menu, so it reaches outside its own
## folder. Each of these has a switch among the settings at the top. They
## run after every define, so a game's own file can set the switches.

init python:

    config.overlay_screens.append("phone_device")
    config.overlay_screens.append("phone_alert")
    config.overlay_screens.append("phone_new_day")
    config.overlay_screens.append("phone_button")
    config.after_load_callbacks.append(phone.after_load)

    # As a callback, so it also comes after the game's own style statements
    # (the gui holds those back until every file has run).
    def phone_style_dialogs():
        if phone.style_dialogs:
            style.confirm_frame.background = Frame(phone.ui("frame.png"))
            style.confirm_frame.xpadding = 15
            style.confirm_frame.ypadding = 10
            style.confirm_prompt_text.color = "#fff"
            style.slot_name_text.color = "#333"

    config.build_styles_callbacks.append(phone_style_dialogs)

init 100 python:

    if phone.replace_game_menu:
        _game_menu_screen = None

    if phone.replace_quick_menu:
        if "quick_menu" in config.overlay_screens:
            config.overlay_screens[config.overlay_screens.index("quick_menu")] = "phone_quick_menu"
        else:
            config.overlay_screens.append("phone_quick_menu")

    if phone.wheel_scrolls_only:
        if 'mousedown_4' in config.keymap['rollback']:
            config.keymap['rollback'].remove('mousedown_4')
        if 'mousedown_5' in config.keymap['rollforward']:
            config.keymap['rollforward'].remove('mousedown_5')

    if phone.thumbnail_size:
        config.thumbnail_width, config.thumbnail_height = phone.thumbnail_size
