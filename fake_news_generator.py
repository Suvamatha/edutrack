import random
subjects = [
    "Suvam Shrestha",
    "Sandhya Shrestha",
    "heros",
    "Miyo",
    "kaja",
]

actions = [
    "eats pizza",
    "dance in",
    "play games",
    "Cooking foods",
    "orders food",
    "cutting woods"
]

places_or_things = [
    "at Mount.Everest",
    "inside parliament office",
    "at tudikhel",
    "at colleges",
    "at roads"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)
    headline = f"Breaking News: {subject} {action} {places_or_thing}"
    print("\n" + headline)
    user_input = input("Do You want to continue? (Yes or No)").strip().lower()
    if(user_input == "no"):
        break
    print("\n Good Bye")
