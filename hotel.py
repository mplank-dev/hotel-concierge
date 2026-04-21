import json
import os

def load_guests():
    if os.path.exists("guests.json"):
        with open("guests.json", "r") as f:
            return json.load(f)
    return {}

def save_guests(guests):
    with open("guests.json", "w") as f:
        json.dump(guests, f, indent=4)

def check_in():
    guests = load_guests()
    guest_name = input("Enter guest name: ")
    if guest_name in guests:
        print("Welcome back " + guest_name + "!")
        print("Your preferred room: " + guests[guest_name]["preferred_room"])
        print("Notes: " + guests[guest_name]["notes"])
    else:
        print("Welcome " + guest_name + "! First time with us?")
        preferred_room = input("Any room preferences? ")
        notes = input("Any special notes? ")
        guests[guest_name] = {
            "preferred_room": preferred_room,
            "notes": notes
        }
        save_guests(guests)
        print("Profile created for " + guest_name + "!")

check_in()