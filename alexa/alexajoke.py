
import tkinter as tk
import random
from pathlib import Path

root = tk.Tk()
root.geometry("500x450")
root.title("Sean Pogi's Joke Machine")
root.resizable(False, False)
root.config(bg="#17172B")


with (Path(__file__).resolve().parent / "resources" / "randomJokes.txt").open(
    "r", encoding="utf-8"
) as file:
    jokes = file.readlines()

current_joke = ""


def tell_joke():
    global current_joke

    current_joke = random.choice(jokes).strip()

    if "?" in current_joke:
        setup, punchline = current_joke.split("?", 1)
        joke_label.config(text=setup + "?")
        answer_label.config(text="")
    else:
        joke_label.config(text=current_joke)
        answer_label.config(text="")



def show_answer():
    if current_joke and "?" in current_joke:
        setup, punchline = current_joke.split("?", 1)
        answer_label.config(text=punchline.strip())



frame = tk.Frame(root, bg="#17172B")
frame.pack(fill="both", expand=True, padx=20, pady=15)


tk.Label(frame, text=" Sean Pogi's",
         font=("Arial", 22, "bold"),
         bg="#17172B", fg="white").pack(pady=(10, 0))

tk.Label(frame, text="Joke Machine",
         font=("Arial", 20, "bold"),
         bg="#17172B", fg="#C4B5FD").pack()

tk.Label(frame, text="Your daily dose of laughter!",
         font=("Arial", 10),
         bg="#17172B", fg="#B9B9D2").pack(pady=5)

card = tk.Frame(frame, bg="#333354",
                highlightbackground="#555580",
                highlightthickness=1)
card.pack(fill="x", pady=20, ipady=15)

joke_label = tk.Label(card,
                      text=" Ready for a joke?\n\nClick below and laugh!",
                      font=("Arial", 14, "bold"),
                      bg="#333354", fg="white",
                      wraplength=400)
joke_label.pack(pady=15, padx=10)

answer_label = tk.Label(card, text="",
                        font=("Arial", 12, "bold"),
                        bg="#333354", fg="#FDE68A",
                        wraplength=400)
answer_label.pack(pady=10)

button_style = {
    "font": ("Arial", 11, "bold"),
    "bg": "#8B5CF6",
    "fg": "white",
    "activebackground": "#A78BFA",
    "activeforeground": "white",
    "width": 22,
    "relief": "flat",
    "cursor": "hand2"
}

tk.Button(frame, text=" Tell Me a Joke",
          command=tell_joke, **button_style).pack(pady=5)

tk.Button(frame, text="Reveal Punchline",
          command=show_answer, **button_style).pack(pady=5)

tk.Button(frame, text="Next Joke",
          command=tell_joke, **button_style).pack(pady=5)


tk.Button(frame, text="Exit",
          command=root.destroy,
          font=("Arial", 10),
          bg="#454568", fg="white",
          activebackground="#555580",
          relief="flat", cursor="hand2",
          width=15).pack(pady=10)


tk.Label(frame, text="Made with Python by Sean Pogi ",
         font=("Arial", 9),
         bg="#17172B", fg="#B9B9D2").pack(pady=5)

root.mainloop()
