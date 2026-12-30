from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
import re

app = Flask(__name__)

# FAQ Questions and Answers
faqs = [
    {
        "question": "What is an internship?",
        "answer": "An internship is a practical training program where students gain work experience and learn new skills."
    },
    {
        "question": "What is an AI internship?",
        "answer": "An AI internship helps students learn Artificial Intelligence, Machine Learning and real-world AI applications."
    },
    {
        "question": "How can I complete my tasks?",
        "answer": "Read the task instructions carefully, understand the requirements, complete the practical work and test your project."
    },
    {
        "question": "What is a project?",
        "answer": "A project is a practical application of your knowledge to solve a particular problem."
    },
    {
        "question": "What is NLP?",
        "answer": "NLP stands for Natural Language Processing. It helps computers understand and process human language."
    },
    {
        "question": "What is a chatbot?",
        "answer": "A chatbot is a computer program that interacts with users and provides answers to their questions."
    },
    {
        "question": "How do I submit my project?",
        "answer": "Complete your project, test it properly and follow the submission instructions provided by your internship organization."
    },
    {
        "question": "Will I get a certificate?",
        "answer": "Certificate eligibility depends on your internship organization's rules and successful completion requirements."
    },
    {
        "question": "Which programming language is used in AI?",
        "answer": "Python is widely used in AI because it has powerful libraries such as NLTK, Scikit-learn and TensorFlow."
    },
    {
        "question": "What is machine learning?",
        "answer": "Machine Learning is a branch of AI that allows computers to learn patterns from data."
    }
]

questions = [faq["question"] for faq in faqs]

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)


def get_answer(user_question):
    cleaned_question = re.sub(
        r"[^a-zA-Z0-9\s]", "", user_question.lower()
    )

    user_vector = vectorizer.transform([cleaned_question])

    similarity = cosine_similarity(
        user_vector, question_vectors
    )

    best_match = similarity.argmax()
    score = similarity[0][best_match]

    if score < 0.15:
        return "Sorry, I couldn't understand your question. Please try asking something related to internships, AI or projects."

    return faqs[best_match]["answer"]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_question = data.get("message", "").strip()

    if not user_question:
        return jsonify({"answer": "Please enter a question."})

    answer = get_answer(user_question)

    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True)