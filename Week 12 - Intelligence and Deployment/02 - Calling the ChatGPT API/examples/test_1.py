import os
from openai import OpenAI

api_key = os.environ.get("AI_API_KEY")

if api_key is None:
    print("No AI_API_KEY set - showing the code shape without calling it.")
    print("""
    from openai import OpenAI

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": "You are a concise ops assistant."},
            {"role": "user", "content": "Summarise: 2 of 5 repos are over limit."},
        ],
    )

    print(response.choices[0].message.content)
    """)
else:
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": "You are a concise ops assistant."},
            {"role": "user", "content": "Summarise: 2 of 5 repos are over limit."},
        ],
    )

    print(response.choices[0].message.content)


dataset_prompt = "Summarise: 13 of 1200 rows are missing a value."
log_prompt = "Explain in plain English: FAILED login from 10.0.0.5 x5."
status_prompt = "Suggest a next step: srv-01 disk usage is at 92%."
print(dataset_prompt, "|", log_prompt, "|", status_prompt)