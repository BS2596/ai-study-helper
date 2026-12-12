import os
import json
from dotenv import load_dotenv
from google import genai


load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
notes = """An operating system (OS) is system software that acts as an intermediary between users and computer hardware so applications can run smoothly.
It manages core resources—including the CPU, main memory, files, and input/output devices—while offering a CLI or GUI for interaction.
Processes and threads handle running programs via scheduling algorithms (like FCFS, SJF, and Round Robin) and synchronization tools like semaphores or mutexes."""
prompt = f"""You are a study assistant. Summarize the following notes below in 5 bullet points: in simple English\n{notes}"""
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents = prompt
)
print(response.text)
quiz_prompt = f"""You are a study assistant. Create a quiz with 5 questions based on the following notes below: in simple English. Return ONLY valid JSON. No extra text, no explaation, no backticks.
Use this format:
[{{"question": "...", "options": ["A", "B", "C", "D"], "answer": "A"}}]\n{notes}"""
quiz_response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents = quiz_prompt
)
quiz = json.loads(quiz_response.text)
for q in quiz:
    print(q["question"])
    for option in q["options"]:
        print(" ", option)
    print("Answer:", q["answer"])
    print()
