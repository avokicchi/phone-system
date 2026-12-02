# A demonstration of the phone in game/phone/. Nothing in this file is part
# of the library: it shows how a game uses it.

define e = Character("Eileen")
image scene_bedroom = "images/backgrounds/bedroom.jpg"

label start:

    scene scene_bedroom with pixellate

    "Stuff is going on"

    $ phone.set_day(1, "Home sweet home")

    # Who's in the phone. A contact's picture is phone/ui/icon_<id>.png.

    $ phone.add_contact('Mom', 'mom')
    $ phone.add_contact('Peter', 'peter')
    $ phone.add_contact('Sandra', 'sandra', create_hidden=True)

    # The gallery. A picture is phone/album/<id>.jpg, and its tags are the
    # albums it shows up in. They're locked until unlock_image().

    $ phone.add_image("default_wallpaper", "The fancy default wallpaper", "wallpapers", unlocked=True)
    $ phone.add_image("kitchen", "Picture of our kitchen", "photo")
    $ phone.add_image("trainstation", "Picture of the local trainstation", "photo")
    $ phone.add_image("sandra", "A picture Sandra sent me", "dog cute")

    # Old messages: day says which game day they're from. Day 1 is the first
    # day of the story, so these are from before it.

    $ phone.add_message("Mom", "mom", "mom", "Dear, can you do the dishes when you get home?", day=-14)
    $ phone.add_message("Mom", "mom", "mom", "I'll bake cookies", day=-14)

    $ phone.add_message("Mom", "mom", "mom", "Oh, I forgot!", day=-13)
    $ phone.add_message("Mom", "mom", "mom", "Be sure to eat your veggies!", day=-13)
    $ phone.add_message("Mom", "mom", "mom", "Love you!", day=-5)
    $ phone.add_message("Player", "player", "mom", "Me too", day=-5, pending=True)

    # And two that are new: without a day, the player has to read them.

    $ phone.add_message("Mom", "mom", "mom", "Will you be a dear and put the garbage out?")
    $ phone.add_message("Mom", "mom", "mom", "Hello?")

    $ phone.add_message("Peter", "peter", "peter", "Hey dude you comin or what", day=-7)
    $ phone.add_message("Player", "player", "peter", "???", day=-7)
    $ phone.add_message("Player", "player", "peter", "Shit I forgot", day=-7)
    $ phone.add_message("Peter", "peter", "peter", "Srsly?", day=-7)
    $ phone.add_message("Player", "player", "peter", "Dude im sorry ill be right there", day=-7)

    # The story

    e "The start of the scene"

    $ phone.enable()

    e "The second message (phone enabled!)"
    e "The third message"
    e "The fourth message (also, after this, a day will pass by)"

    $ phone.set_day(2, "A plot twist!")

    e "The fifth message"
    e "The sixth message"
    e "7: After this there should be a new message from mom"
    $ phone.add_message("Mom", "mom", "mom", "You have to read this before you can continue!", blocking=True)
    $ phone.add_message("Peter", "peter", "peter", "This is a new message, but it's not blocking.")

    $ phone.unlock_image("sandra")
    e "We unlocked a gallery image for you"
    $ phone.block_until_no_notifications("I should make sure my new images are seen before I continue.", "gallery")

    $ phone.block_until_no_notifications("I should make sure my BLOCKING messages (mom) are read before I continue.", "messages")
    e "The eighth message"
    $ phone.unlock_image("kitchen")

    $ phone.add_message("Peter", "peter", "peter", "Hey, silly?")
    $ phone.unlock_image("trainstation")
    e "The ninth message"

    e "You're about to meet a new contact"
    $ phone.unlock_contact("sandra")
    e "We've unlocked Sandra as a contact. check your contacts. "
    $ phone.block_until_no_notifications("We won't allow you to continue unless your notifications of type contacts are clear", "contacts")
    $ phone.add_message("Sandra", "sandra", "sandra", "Hey, you're kinda cute so I added you", blocking=True, advance_dialogue=True)

    $ phone.block_until_no_notifications("Hey, you should check your messages, Sandra said something.", "messages")

    e "Sandra said you're cute, change expression to blush"

    return
