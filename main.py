from js import document #type: ignore

# this line is the classmate data model.
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    # this line returns a short intro sentence.
    def introduce(self):
        return f"Hello! I'm {self.name}, a student from {self.section}. My favorite subject is {self.favorite_subject}."

# this line is the initial classmates list.
classmates = [
    Classmate("Lucas", "Amethyst", "Math"),
    Classmate("Shia", "Topaz", "Science"),
    Classmate("Jairo", "Sapphire", "English"),
    Classmate("Adrian", "Ruby", "TLE"),
    Classmate("Gavin", "Jade", "Music and Arts"),
]

# this line reads and trims input text.
def get_input(id):
    return document.getElementById(id).value.strip() # this line removes whitespace from the input value.

# this line shows all introductions.
def show_introductions(event=None): # this line displays classmates in the output area.
    # this line prevents form submit if an event is passed.
    if event is not None:
        event.preventDefault()
    output = document.getElementById("output")
    message = document.getElementById("message")
    # this line builds HTML cards for each classmate.
    cards = [
        f"<p class='intro-card'>{classmate.introduce()}</p>"
        for classmate in classmates #This line loops through each classmate and creates a paragraph element with the introduction text, styled with the 'intro-card' class.
    ]
    output.innerHTML = "".join(cards) # this line joins cards into one HTML string.
    if event is not None:
        message.innerText = "Classmate list refreshed."

# this line adds a new classmate from the form.
def add_classmate(event=None):
    name = get_input("name")
    section = get_input("section")
    favorite_subject = get_input("favorite_subject")
    message = document.getElementById("message")

    # this line checks required fields.
    if not (name and section and favorite_subject): # this line checks if any of the fields are empty.
        message.innerText = "Please fill in every field."
        return

    classmates.append(Classmate(name, section, favorite_subject)) # this line adds the new classmate.
    message.innerText = "Classmate added. Click Show List to view the updated list." # this line shows confirmation.

    # this line clears the form fields.
    for field in ("name", "section", "favorite_subject"):
        document.getElementById(field).value = "" # this line resets the input field.

# this line is an alias for show button handler.
def show_intro(event=None):
    show_introductions(event)


