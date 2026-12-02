A phone for your Ren'Py game: contacts, messages, a gallery, and the game's save, load and settings pages as apps on it. Made with Ren'Py 8.2.

![The phone open on a conversation, over the demo's bedroom](screenshot.png)

## installation:

* Drop the `game/phone/` folder into your own game/ folder.
* That's the whole thing: the code, the images and the sounds all live in there.

Heads up: it takes the name `phone`, so your game can't have its own variable called `phone`. It also replaces a few things of the game's own, each with a switch: see "What it changes in your game" below.

In your script, at the moment you want the player to have the phone:

    $ phone.enable()

And when a new day starts:

    $ phone.set_day(2, "A cool subtitle")

That's it. The `game/script.rpy` that comes with this is a small demo that uses all of it.

## Features:

* A phone that replaces the regular game menu
* Contacts screen with details about characters/unlocking
* Messages system, with blocking and nonblocking messages allowing for gameplay interaction
* Setting the game day, which shows on the phone and in Messages
* Gallery with unlocking linked to gameplay
* Chat history from before the story starts
* Setting wallpapers! Woo!
* Day transitions (w.i.p.)
* Everything is saved, loaded and rolled back with the game
* The phone's own texts are marked for translation, like the rest of your game's

## Available functions

**phone.enable()**, **phone.disable()**

    Shows or hides the phone's button. Without enable() there's no phone.

**phone.add_contact(display name, id(, create_hidden=False))**

    Adds a contact to the phone. Its picture should be at game/phone/ui/icon_id.png (120 by 120 pixels).

**phone.unlock_contact(id(, is_read=False))**

    If a contact was created hidden, this shows it. With is_read=True it won't put a bell on the Contacts app.

**phone.add_image(id, description, tags(, is_read=False, unlocked=False))**

    Adds a picture to the gallery. The image should be at game/phone/album/id.jpg. Tags are separated by spaces, and each tag is an album. Pictures are locked (not shown) unless you pass unlocked=True.

**phone.unlock_image(id)**

    Unlocks a gallery picture, and puts it first, as the newest.

**phone.add_message(sender display name, sender id, conversation id, message(, day=-14, blocking=False, advance_dialogue=False, pending=False, image=None, notification=True, notification_sound=True))**

    Sends a phone message. The conversation id is the id of the contact the conversation is with; the sender is that contact, or the player ("player", see Settings).
    day makes it a message from the past: it's a game day, where 1 is the first day of the story, so day=-14 is two weeks before it. Such a message is already read. Without day, the message arrives now and the player has to read it.
    blocking makes block_until_no_notifications wait for it. advance_dialogue moves the story on when it's read. pending shows it as still sending. image is the id of a picture to attach.

**phone.block_until_no_notifications(message(, category="messages"))**

    Repeats the message until the player has looked at what's new. category is "messages" (waits for the messages sent with blocking=True), "contacts" or "gallery".

**phone.set_day(day(, subtext, image))**

    Sets the current game day, with a full-screen transition. subtext is the line below the day. image is an optional backdrop: a path like "images/days/day_1.png" or an image name like "day 1". Without it you get phone/misc/newday.jpg.
    What moves over it is phone.day_effects, a list of image names. Fireflies by default; for the drifting flakes: define phone.day_effects = [ "phone_day_snow" ]. Your own particles can go there too.

**phone.date(day)**, **phone.format_date(day(, format))**

    The calendar date of a game day: a Python date, or text ("03 July, 3802"). Leave the day out for today. phone.day is the current game day.

**phone.alert(message)**

    Puts a "Notice" box on the phone.

**phone.open()**, **phone.close()**, **phone.open_section(name)**

    Takes the phone out, puts it away, or opens an app: "home", "messages", "contacts", "gallery", "save", "load", "settings", "help".

## Settings

Change these with a define, anywhere in your game:

    define phone.me = "alex"
    define phone.my_name = "Alex"
    define phone.base_date = "2026-01-01"

* `phone.me`, `phone.my_name`, `phone.carrier`, `phone.profile_title`: the player's id in messages, their name on the settings page, the network's name in the status bar, and the heading over their name ("Pawsung Profile").
* `phone.base_date`, `phone.pretty_date_format`: the date of day 1, and how dates are shown.
* `phone.contact_icon_path`, `phone.album_path`: where the pictures are found.
* `phone.default_wallpaper`
* `phone.open_sound`, `phone.close_sound`, `phone.message_sound`, `phone.day_sound`: a file in phone/audio/, or a full path. None is silence.
* `phone.day_backdrop`, `phone.day_effects`: the picture behind the day transition, and the images that move over it.
* `phone.file_slots`, `phone.file_pages`: save slots on a page, and the number of pages.
* `phone.received_message` and the other notification texts.

A simpler device, or one that isn't a phone at all:

    define phone.apps = [ "messages", "contacts" ]
    define phone.status_bar = False
    define phone.ui_dir = "tablet/ui/"

* `phone.apps`: the apps on the home screen, in order. Leave out what your device doesn't have. Without "save", "load" and "settings" the player needs your game's own menu, so set `phone.replace_game_menu` to False as well.
* `phone.status_bar`, `phone.call_button`, `phone.send_box`: False takes away the bar with the network's name and the signal icons, the call button beside each contact, and the box in Messages that looks like you could type in it.
* `phone.day_text`: a function for a calendar of your own. It's given a game day (None for the home screen's date) and returns the text to show.
* `phone.ui_dir`: the folder of the phone's own pictures. For another look, copy `phone/ui/` into your game, redraw the pictures under the same names and sizes, and point this at the copy. Colours, sizes and fonts are in the `phone_...` styles (`phone/phone_styles.rpy`); change them with style statements of your own under `init offset = 1`.

The full list, with comments, is at the top of `phone/phone.rpy`.

## What it changes in your game

The phone is made to stand in for the game menu, so it reaches outside its own folder. Each of these has a switch: set it to False to keep your game's own.

    define phone.replace_game_menu = False

* `phone.replace_game_menu`: Escape and right click no longer open the game menu. While there's no phone yet, a "Main menu" link shows in the corner.
* `phone.replace_quick_menu`: the phone's quick menu is shown in place of your `quick_menu` screen. Its Back puts the phone away first.
* `phone.wheel_scrolls_only`: the mouse wheel no longer rolls back, so scrolling the phone can't take the story with it.
* `phone.thumbnail_size`: save thumbnails are 307 by 190 pixels, the size of the phone's slots. None keeps your game's size.
* `phone.style_dialogs`: the "Are you sure?" dialogs get the phone's dark panel and white text, and the names of save slots a dark colour.
* `phone.stack_notifications`: every `renpy.notify()` shows stacked, several at once.
* `phone.day_stops_music`: the day transition fades the music out.

With all of them off the phone is only a phone: messages, contacts and the gallery, next to the menus your game already has. Its save, load, settings and help apps are still there, unless you leave them out of `phone.apps`.

## Credits and license

The code is under the MIT license (see `LICENSE`, or `game/phone/LICENSE.txt`, which travels with the folder): do what you like with it, just keep the license file with it. Some of what's in the folder has its own terms:

* The stacked notifications (`phone/phone_notify.rpy`) are a modified version of https://github.com/RenpyRemix/multi-notify, MIT, see `phone/LICENSE-multi-notify.txt`.
* The glyphs in the app icons and the status bar are Google's [Material icons](https://fonts.google.com/icons), Apache 2.0, see `phone/LICENSE-material-icons.txt`. I recoloured them and put the app ones on tiles.

The pictures (the phone, its panels and frames, the wallpaper, the day backdrop, and the demo's contacts, photos and bedroom) are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use them in your own games, commercial ones too, and change them, as long as you credit me. Something like "Phone art by Cachecat" in your credits is plenty. The demo's characters and scenes were generated with PixelLab.

unlock.ogg and lock.ogg in `game/phone/audio/` are mine, and under CC BY 4.0 like the pictures. The other sounds are from freesound.org, converted to .ogg:

* newday.ogg: ["Orchestral Outro Theme"](https://freesound.org/people/TheoJT/sounds/569780/) by TheoJT, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
* click.ogg: ["Click"](https://freesound.org/people/complex_waveform/sounds/213148/) by complex_waveform, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
* notification.ogg: ["UI Toast Notification"](https://freesound.org/people/Qvantor/sounds/878254/) by Qvantor, CC0

If you keep the first two in your game, you have to credit their authors too.
