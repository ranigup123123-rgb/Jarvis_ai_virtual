 
from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("key_QR4k71UyQTXV46zd")
)

def aiprocess(command):

    try:
        completion = client.chat.completions.create(
            model=" gpt-6.3-astra",
            messages=[
                {
                    "role": "system",
                    "content": "You are Jarvis, a helpful AI assistant."
                },
                {
                    "role": "user",
                    "content": command
                }
            ]
        )

        return completion.choices[0].message.content

    except Exception as e:
        print("Error:", e)
        return "Sorry, I cannot answer right now."

 
