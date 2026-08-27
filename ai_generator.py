import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_summary(text):

    prompt = f"""
You are a helpful study assistant.

Summarize the following study material.

Make the summary:
- Easy to understand
- Well organized
- Useful for exam revision
- Include important definitions and concepts

Study material:

{text}
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text
def generate_quiz(text):

    prompt = f"""
You are a study assistant.

Create 10 multiple-choice questions from the following study material.

For each question provide:
1. The question
2. Four options: A, B, C, D
3. The correct answer
4. A short explanation

Make the questions useful for exam revision.
Make the questions based only on the provided study material.

Study material:

{text}
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text
def generate_flashcards(text):

    prompt = f"""
You are a study assistant.

Create 10 useful flashcards from the following study material.

For each flashcard provide:

Question:
Answer:

Make the flashcards:
- Easy to understand
- Useful for exam revision
- Focused on important concepts and definitions
- Based only on the provided study material

Study material:

{text}
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text
def generate_revision(text):

    prompt = f"""
You are an exam preparation assistant.

Create revision material from the following study material.

Include:

1. Important topics
2. Important definitions
3. Important concepts
4. Important questions to remember
5. Quick revision points

Keep the material concise and useful for exam preparation.

Use headings and bullet points to make it easy to revise.

Base everything only on the provided study material.

Study material:

{text}
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text