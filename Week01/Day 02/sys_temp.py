import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")


if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")


client = Groq(api_key=my_api_key)

model="llama-3.3-70b-versatile"
role="user"
prompt="Suggest a name for my tech brand"

message_system = {
    "role":"system",
    "content":"You are spealist in branding and marketing. You will suggest a name for a tech brand based on the prompt provided by the user."
}

message={
    "role": role,
    "content": prompt
}

messages=[message_system, message]

response = client.chat.completions.create(model=model, messages=messages, temperature=2)

print (response.choices[0].message.content)