
import tkinter as tk

root = tk.Tk()
root.geometry("500x400")
root.title("Math Quiz")
root.resizable(False, False)

score = 0
number = 0
attempts = 0
current_stage = ""

stages = {
    "Easy": [
        ("10 + 5 = ?", "15"),
        ("20 - 8 = ?", "12"),
        ("12 + 9 = ?", "21"),
        ("15 - 7 = ?", "8"),
        ("25 + 15 = ?", "40")
    ],

    "Medium": [
        ("6 x 4 = ?", "24"),
        ("30 / 5 = ?", "6"),
        ("8 x 7 = ?", "56"),
        ("72 / 9 = ?", "8"),
        ("12 x 6 = ?", "72")
    ],

    "Hard": [
        ("125 + 275 = ?", "400"),
        ("150 - 65 = ?", "85"),
        ("15 x 12 = ?", "180"),
        ("144 / 12 = ?", "12"),
        ("25 x 16 = ?", "400")
    ]
}


# Clear previous page
def delete_pages():
    for frame in main_frame.winfo_children():
        frame.destroy()


# Home page
def home_page():
    delete_pages()
    frame = tk.Frame(main_frame, bg="white")

    tk.Label(frame, text="Welcome to Math Quiz!",
             font=("Arial", 20, "bold"),
             bg="white").pack(pady=50)

    tk.Label(frame, text="Ready to test your math skills?",
             bg="white").pack(pady=10)

    tk.Button(frame, text="Start Quiz",
              command=stage_page).pack(pady=10)

    frame.pack()


# Choose difficulty
def stage_page():
    delete_pages()
    frame = tk.Frame(main_frame, bg="white")

    tk.Label(frame, text="Choose Your Stage",
             font=("Arial", 20, "bold"),
             bg="white").pack(pady=30)

    tk.Button(frame, text="Easy Stage",
              width=20,
              command=lambda: start_quiz("Easy"),
              bg="#d9f2df").pack(pady=8)

    tk.Button(frame, text="Medium Stage",
              width=20,
              command=lambda: start_quiz("Medium"),
              bg="#fff0cc").pack(pady=8)

    tk.Button(frame, text="Hard Stage",
              width=20,
              command=lambda: start_quiz("Hard"),
              bg="#ffdada").pack(pady=8)

    frame.pack()


# Start quiz
def start_quiz(stage):
    global score, number, attempts, current_stage

    score = 0
    number = 0
    attempts = 0
    current_stage = stage

    show_question()


# Show questions
def show_question():
    global attempts
    attempts = 0

    delete_pages()
    frame = tk.Frame(main_frame, bg="white")

    questions = stages[current_stage]

    if number < len(questions):

        tk.Label(frame, text=current_stage + " Stage",
                 font=("Arial", 16, "bold"),
                 bg="white").pack(pady=10)

        tk.Label(frame, text=f"Question {number + 1} of 5",
                 bg="white").pack(pady=5)

        tk.Label(frame, text=questions[number][0],
                 font=("Arial", 22, "bold"),
                 bg="white").pack(pady=20)

        answer = tk.Entry(frame, font=("Arial", 15),
                          justify="center")
        answer.pack(pady=10)
        answer.focus()

        feedback = tk.Label(frame, text="Good luck, pogi!",
                            bg="white", font=("Arial", 11))
        feedback.pack(pady=10)

        def check_answer():
            global score, attempts

            user_answer = answer.get().strip()

            if user_answer == "":
                feedback.config(text="Please enter your answer!")
                return

            try:
                int(user_answer)
            except ValueError:
                feedback.config(
                    text="Error! Please enter numbers only.",
                    fg="red")
                return

            if user_answer == questions[number][1]:
                score += 1
                feedback.config(text="plus points ka pogi!",
                                fg="green")
                submit_button.config(state="disabled")
                next_button.pack(pady=10)

            else:
                attempts += 1

                if attempts == 1:
                    feedback.config(
                        text="Wrong answer! One more chance, pogi!",
                        fg="orange")
                    answer.delete(0, tk.END)

                else:
                    feedback.config(
                        text="nice try pogi, another chance ulit",
                        fg="red")
                    submit_button.config(state="disabled")
                    next_button.pack(pady=10)

        def next_question():
            global number
            number += 1
            show_question()

        submit_button = tk.Button(frame, text="Submit",
                                  command=check_answer)
        submit_button.pack(pady=10)

        next_button = tk.Button(frame, text="Next Question",
                                command=next_question)

    else:
        tk.Label(frame, text=current_stage + " Completed!",
                 font=("Arial", 22, "bold"),
                 bg="white").pack(pady=35)

        tk.Label(frame, text=f"Your Score: {score}/5",
                 font=("Arial", 18),
                 bg="white").pack(pady=10)

        tk.Button(frame, text="Choose Another Stage",
                  command=stage_page).pack(pady=10)

        tk.Button(frame, text="Try Again",
                  command=lambda: start_quiz(current_stage)).pack()

    frame.pack(fill="both", expand=True)


# Left side menu
options_frame = tk.Frame(root, bg="#22263d",
                         width=120, height=400)
options_frame.pack(side="left", fill="y")
options_frame.pack_propagate(False)

tk.Label(options_frame, text="MATH QUIZ",
         bg="#22263d", fg="white",
         font=("Arial", 14, "bold")).pack(pady=30)

tk.Button(options_frame, text="Home",
          command=home_page).pack(pady=10)

tk.Button(options_frame, text="Quiz",
          command=stage_page).pack(pady=10)


# Right side content
main_frame = tk.Frame(root, bg="white",
                      highlightbackground="black",
                      highlightthickness=2)

main_frame.pack(side="left", fill="both", expand=True)

home_page()

root.mainloop()
