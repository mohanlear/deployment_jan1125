# Create an app.py file that can Summarization and 
# classification given a user can pass any text using openai llms and streamlit
import streamlit as st # web interface in minutes
st.title("Summarization using OpenAI")
st.subheader("Paste the content that needs to be summarized.")
user_text = st.text_area("Text to summarize")
print("user provided text: ", user_text)
## Is 8501 default port for streamlit ? Yes
## Streamlit running local? If my data is confidential, can i use Streamlit
## is streamlit is similar to Angular js (front end framework) or 
# # th is is simple web utility for AI
# 

from openai import OpenAI
import json

# -----------------------------
# OpenAI Client
# -----------------------------
client = OpenAI()

# -----------------------------
# OpenAI Summarization
# -----------------------------

# -----------------------------
# Prompt
# -----------------------------
system_prompt = """
You are an analyst who is good at summarizing and classifying text.

Step 1: Summarize the below content in one sentence.
Step 2: Classify the content into a category like:
"sales", "customer service", "operations", "politics", "sports", "Company related"

Return output strictly in JSON format. No ''json'' in front of the output. Strictly get the output in JSON only.:
{
  "summarized_content": "...",
  "classification": "..."
}
"""
if st.button("Summarize"):
    # -----------------------------
    # OpenAI Summarization
    # -----------------------------
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_text}
        ]
    )
    # -----------------------------
    # Streamlit Output
    # -----------------------------
    result = response.choices[0].message.content
    result = result.replace("```json", "").replace("```", "")
    result = result.replace("json", "")
    st.write(result)
    print("result:", result)
    # parse the json to strcutured output and show the user seperatly.
    # Parse JSON safely
    try:
        json_output = json.loads(result)
        st.subheader("Summarized Content")
        st.write(json_output["summarized_content"])
        st.subheader("Classification")
        st.write(json_output["classification"])
    except Exception as e:
        st.error("Failed to parse model output")
        st.code(result)



