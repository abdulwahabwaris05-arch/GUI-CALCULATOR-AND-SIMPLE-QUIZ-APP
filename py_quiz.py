import tkinter as tk
from tkinter import StringVar

# ================= WINDOW =================
root = tk.Tk()
root.geometry("800x700")
root.title("Standard Quiz App")
root.config(bg="#f5f5f5")

# ================= QUIZ DATA =================
quiz_data = [
    {
        "question": "What is 1 + 1?",
        "options": ["1", "2", "3", "4"],
        "answer": "2"
    },

    {
        "question": "What is 2 + 2?",
        "options": ["2", "3", "4", "5"],
        "answer": "4"
    },

    {
        "question": "What is 3 + 3?",
        "options": ["5", "6", "7", "8"],
        "answer": "6"
    },

    {
        "question": "What is 4 + 4?",
        "options": ["6", "7", "8", "9"],
        "answer": "8"
    },

    {
        "question": "What is 5 + 5?",
        "options": ["8", "9", "10", "11"],
        "answer": "10"
    }
]

# ================= VARIABLES =================
current_question = 0
score = 0
selected = StringVar()
user_answers = []

# ================= TITLE =================
title_label = tk.Label(
    root,
    text="QUIZ APPLICATION",
    font=("Verdana", 24, "bold"),
    bg="#f5f5f5",
    fg="royalblue"
)

title_label.pack(pady=20)

# ================= QUESTION FRAME =================
frame = tk.Frame(root, bg="white", padx=20, pady=20)
frame.pack(padx=20, pady=10, fill="both", expand=True)

# ================= QUESTION NUMBER =================
question_number_label = tk.Label(
    frame,
    text="",
    font=("Verdana", 14, "bold"),
    bg="white",
    anchor="w"
)

question_number_label.pack(fill="x", pady=5)

# ================= QUESTION LABEL =================
question_label = tk.Label(
    frame,
    text="",
    font=("Verdana", 18),
    bg="white",
    wraplength=700,
    justify="left"
)

question_label.pack(pady=20, anchor="w")

# ================= OPTION BUTTONS =================
radio_buttons = []

for i in range(4):

    radio = tk.Radiobutton(
        frame,
        text="",
        variable=selected,
        value=i,
        font=("Verdana", 15),
        bg="white",
        anchor="w",
        justify="left",
        padx=10,
        command=lambda: lock_answer()
    )

    radio.pack(fill="x", pady=8)

    radio_buttons.append(radio)

# ================= RESULT BOX =================
result_box = tk.Text(
    frame,
    height=15,
    font=("Verdana", 12),
    bg="#fafafa",
    wrap="word"
)

# ================= FUNCTIONS =================

# Lock answer after selection
def lock_answer():

    for btn in radio_buttons:
        btn.config(state="disabled")


# Load question
def load_question():

    selected.set(None)

    if current_question < len(quiz_data):

        question_data = quiz_data[current_question]

        question_number_label.config(
            text=f"Question {current_question + 1} of {len(quiz_data)}"
        )

        question_label.config(
            text=question_data["question"]
        )

        options = question_data["options"]

        for i in range(4):

            radio_buttons[i].config(
                text=options[i],
                state="normal"
            )

    else:
        show_results()


# Next question
def next_question():

    global current_question
    global score

    # Prevent moving without answer
    if selected.get() == "":
        return

    selected_option = int(selected.get())

    chosen_answer = quiz_data[current_question]["options"][selected_option]

    correct_answer = quiz_data[current_question]["answer"]

    user_answers.append(chosen_answer)

    if chosen_answer == correct_answer:
        score += 1

    current_question += 1

    load_question()


# Show final result
def show_results():

    question_number_label.pack_forget()
    question_label.pack_forget()

    for btn in radio_buttons:
        btn.pack_forget()

    next_button.pack_forget()

    result_box.pack(fill="both", expand=True, pady=10)

    result_box.delete("1.0", tk.END)

    result_box.insert(
        tk.END,
        f"FINAL SCORE: {score} / {len(quiz_data)}\n\n"
    )

    for i in range(len(quiz_data)):

        question = quiz_data[i]["question"]

        correct_answer = quiz_data[i]["answer"]

        user_answer = user_answers[i]

        result_box.insert(
            tk.END,
            f"{i + 1}. {question}\n"
        )

        result_box.insert(
            tk.END,
            f"Your Answer: {user_answer}\n"
        )

        result_box.insert(
            tk.END,
            f"Correct Answer: {correct_answer}\n"
        )

        if user_answer == correct_answer:
            result_box.insert(
                tk.END,
                "Status: Correct ✅\n\n"
            )

        else:
            result_box.insert(
                tk.END,
                "Status: Wrong ❌\n\n"
            )

# ================= NEXT BUTTON =================
next_button = tk.Button(
    root,
    text="Next Question",
    font=("Verdana", 15, "bold"),
    bg="royalblue",
    fg="white",
    padx=20,
    pady=10,
    command=next_question
)

next_button.pack(pady=20)

# ================= START APP =================
load_question()

root.mainloop()