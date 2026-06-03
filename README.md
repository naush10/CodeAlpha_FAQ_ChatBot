AI FAQ Chatbot

Overview

This project is an AI-powered FAQ Chatbot developed as part of the CodeAlpha Artificial Intelligence Internship.

The chatbot uses Natural Language Processing (NLP) techniques to match user questions with the most relevant FAQ and provide accurate responses.

Features

- Interactive chatbot interface using Streamlit
- FAQ-based question answering
- TF-IDF Vectorization
- Cosine Similarity for question matching
- User-friendly web interface

Technologies Used

- Python
- Streamlit
- Scikit-learn

How It Works

1. User enters a question.
2. The chatbot converts questions into numerical vectors using TF-IDF.
3. Cosine Similarity is used to compare the user's question with stored FAQs.
4. The most similar FAQ is selected.
5. The corresponding answer is displayed.

Installation

pip install -r requirements.txt

Run the Project

streamlit run app.py

Sample Questions

- What is AI?
- What is Machine Learning?
- What is Deep Learning?
- What is Python?
- What is Data Science?

Author

Nausheen Haider

CodeAlpha Artificial Intelligence Internship Project