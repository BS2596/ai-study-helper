# AI Study Helper
A web app that turns your study notes into a quick summary and practice quiz. Paste your notes, and the app uses Gemini API to generate a 5-point summary and 5 multiple choice questions you can answer and check instantly. Built for students who want a fast way to revise before exam.

## Features
- Summarize pasted notes into 5 simple bullet points
- Generates 5 multiple choice questions from the notes
- Lets you select an answer and check it instantly
- Shows the correct answer when you get it wrong
- Tracks your score across the quiz

## Tech Stack
- Python
- Streamlit
- Gemini API (google-genai)

## Screenshots
![Summary](screenshots/summarize.png)
![Quiz](screenshots/quiz.png)
![Score](screenshots/score.png)

## How to Run
1. Clone the repo
'''
git clone https://github.com/BS2596/ai-study-helper.git
cd ai-study-helper
'''

2. Install dependencies
'''
pip install -r requirements.txt
'''

3. Create a '.env' file and add your Gemini API key
'''
GEMINI_API_KEY=your_key_here
'''

4. Run the App
'''
streamlit run app.py
'''

## What I Learned
- Calling an LLM API from Python and keeping the API key safe using a '.env' file
- Prompt Engineering: Writing clear prompts and forcing structures JSON output
- Parsing JSON responses and turning them into interactive UI elements
- Managing app state in Streamlit using 'st.session_state'
- Debugging real issues like duplicate widget keys and indentation errors

## Future Improvements
- Upload notes as a PDF
- Choose difficulty level and the number of questions
- Language support
- Handle invalid API responses with better error messages