import os
import json
import streamlit as st 
from dotenv import load_dotenv
from google import genai


load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

st.title("AI Study Helper")
notes = st.text_area("""""", height=200)
if st.button("Summarize Notes"):
    if notes.strip == "":
        st.warning("Please enter some notes to summarize.")
    else:
        prompt = f"""You are a study assistant. Summarize the following notes below in 5 bullet points: in simple English\n{notes}"""
        with st.spinner("Generating summary..."):
            response = client.models.generate_content(
              model="gemini-3.5-flash",
              contents = prompt
            )
            st.session_state["summary"]=response.text
if "summary" in st.session_state:
    st.subheader("Summary:")
    st.write(st.session_state["summary"])
if st.button("Generate Quiz"):
    if notes.strip == "":
        st.warning("Please enter some otes to generate a quiz.")
    else:
        quiz_prompt = f"""You are a study assistant. Create a quiz with 5 questions based on the following notes below: in simple English. Return ONLY valid JSON. No extra text, no explanation, no backticks.
        Use this format:
        [{{"question": "...", "options": ["option 1 text", "option 2 text", "option 3 text", "option 4 text"], "answer": "exact text of the correct option"}}]\n{notes}"""
        with st.spinner("Generating quiz..."):
            quiz_response = client.models.generate_content(
                model = "gemini-3.5-flash",
                contents = quiz_prompt
            )
            st.session_state.quiz = json.loads(quiz_response.text)
            st.session_state["results"]={}
if "quiz" in st.session_state:
    st.subheader("Quiz:")
    for i, q in enumerate(st.session_state.quiz):
        st.write(f"**Q{i+1}: {q['question']}**")
        selected = st.radio("Choose one", q["options"], key=f"q{i}", index=None)
        if st.button("Check Answer", key=f"check{i}"):
            if selected is None:
                st.warning("Please select an option before checking the answer.")
            else:
                is_correct = (selected == q["answer"])
                st.session_state["results"][i]=is_correct
                if is_correct:
                    st.success("Correct!")
                else:
                    st.error(f"Incorrect! The correct answer is: {q['answer']}")
    results = st.session_state["results"]
    if len(results)>0:
            score=sum(results.values())
            st.subheader(f"Score: {score}/{len(st.session_state['quiz'])}")