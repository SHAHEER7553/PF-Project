import streamlit as st

# ---------- OOP CLASSES ----------

class Question:
    def __init__(self, question, options, answer):
        self.question = question
        self.options = options
        self.answer = answer


class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0

    def start_quiz(self):
        for q in self.questions:
            user_answer = st.radio(q.question, q.options)
            if user_answer == q.answer:
                self.score += 1


# ---------- QUESTIONS ----------

math_questions = [
    Question("What is 2 + 2?", ["3", "4", "5"], "4"),
    Question("What is 5 x 3?", ["15", "10", "8"], "15"),
    Question("What is 10 - 4?", ["6", "5", "4"], "6")
]

science_questions = [
    Question("What is the Sun?", ["Planet", "Star", "Moon"], "Star"),
    Question("What is the formula of water?", ["H2O", "CO2", "O2"], "H2O"),
    Question("What do humans breathe?", ["Oxygen", "Carbon", "Nitrogen"], "Oxygen")
]

computer_questions = [
    Question("What is the full form of CPU?", 
             ["Central Process Unit", "Central Processing Unit", "Control Processing Unit"], 
             "Central Processing Unit"),
    Question("What is Python?", ["Game", "Language", "Browser"], "Language"),
    Question("What is Streamlit used for?", ["Web Apps", "Games", "Editing"], "Web Apps")
]

# ---------- STREAMLIT USER INTERFACE ----------

st.title("📘 Simple Quiz App")

subject = st.selectbox("Select a subject:", ["Math", "Science", "Computer"])

if subject == "Math":
    quiz = Quiz(math_questions)
elif subject == "Science":
    quiz = Quiz(science_questions)
else:
    quiz = Quiz(computer_questions)

quiz.start_quiz()

if st.button("Submit Quiz"):
    st.success(f"🎉 Your Score: {quiz.score} / 3")
