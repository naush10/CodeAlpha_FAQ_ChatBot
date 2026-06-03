import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.title("AI FAQ Chatbot")

faq_questions = [
    "What is AI?",
    "What is Machine Learning?",
    "What is Deep Learning?",
    "What is Python?",
    "What is Data Science?" ,
    "What is NLP?",
    "What is Computer Vision?",
    "What is a Neural Network?",
    "What is Streamlit?",
    "What is Scikit-learn?",
    "What is Generative AI?",
    "What is ChatGPT?",
    "What is Supervised Learning?",
    "What is Unsupervised Learning?",
    "What is a Dataset?"
]

faq_answers = [
    "Artificial Intelligence is the simulation of human intelligence by machines.",
    "Machine Learning is a subset of AI that allows systems to learn from data.",
    "Deep Learning is a subset of Machine Learning based on neural networks.",
    "Python is a popular programming language used in AI and Data Science.",
    "Data Science is the process of extracting insights from data."
    "Natural Language Processing helps computers understand human language.",
    "Computer Vision enables computers to interpret images and videos.",
    "A Neural Network is a model inspired by the human brain.",
    "Streamlit is a Python framework used to build web applications.",
    "Scikit-learn is a machine learning library for Python.",
    "Generative AI creates new content such as text, images, and audio.",
    "ChatGPT is an AI chatbot developed by OpenAI.",
    "Supervised Learning uses labeled data for training.",
    "Unsupervised Learning finds patterns in unlabeled data.",
    "A dataset is a collection of data used for analysis or training."
]

user_question = st.text_input("Ask a question")

if st.button("Get Answer"):
    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        faq_questions + [user_question]
    )

    similarity = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    )

    best_match = similarity.argmax()
    st.write("Best matching question:", 
             faq_questions[best_match])
    st.success(faq_answers[best_match])