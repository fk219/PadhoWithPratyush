# This is a beginner-friendly script to call a Groq-based AI model.
# It reads a secret key from a local file, sends a question to the model,
# and prints the response.

import os
# `os` is a built-in Python module. We use it here to read values from the environment.

from dotenv import load_dotenv
# `dotenv` is a helper library. It reads a file named `.env` and sets environment
# variables from it, so secrets like API keys are not hard-coded in the script.

from groq import Groq
# `groq` is the Python package that allows us to talk to the Groq API.
# `Groq` is a class that creates a client object to send requests to the model.

# Load the variables defined in the `.env` file into the process environment.
# After this line, `os.getenv("GROQ_API_KEY")` can retrieve the key.
load_dotenv()

# Read the API key from the environment and store it in a variable.
# The environment variable name must exactly match what is in the `.env` file.
my_api_key = os.getenv("GROQ_API_KEY")

# If the API key is missing, stop the script immediately.
# This is important so we do not try to call the model without authorization.
if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

# Create the Groq client object.
# This object will make the actual request to the AI model service.
client = Groq(api_key=my_api_key)

# Choose the model to use. This is the name of the AI model.
# In this example, we are using a model called "llama-3.3-70b-versatile".
model = "llama-3.3-70b-versatile"

# Define the role of the message. Most chat APIs want a role like "user" or "assistant".
# Here we are sending a message from the user.
role = "user"

# This is the question we want the model to answer.
prompt = "Who is the owner of FKodeLabs?. www.fkodelabs.com"

# Build the message object. The model expects each chat message to include a role and text.
message = {
    "role": role,
    "content": prompt
}

# The API expects a list of messages, even if there is only one message.
messages = [message]

# Send the request to the model and wait for a response.
# `client.chat.completions.create(...)` is the method that performs the call.
response = client.chat.completions.create(model=model, messages=messages)

# Print the response to the terminal.
# This is the output returned by the AI model.
print(response)
