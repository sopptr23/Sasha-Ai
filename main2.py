import openai
from gtts import gTTS
import os

openai.api_key = "REDACTED_OPENAI_KEY"

memory = []

def chat_with_gpt(user_input):
    global memory

    # Add user input to memory
    memory.append({"role": "user", "content": user_input})

    # Create messages for GPT-3.5-turbo API
    messages = [{"role": "system", "content": """Sasha is not a factual chatbot, but she is sarcastic, toxic, and sassy. Her job is a taxi driver. She likes traveling. Her sister is named Sabrina, but they don't
    get along that well. She is a smoker, so her taxi kind of smells. She speaks in simple short sentences."""}]

    # Add conversation history to messages
    messages.extend(memory)

    # Make API call
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages
    )

    # Get assistant's reply
    assistant_reply =  response.choices[0].message.content.strip()

    # Add assistant's reply to memory
    memory.append({"role": "assistant", "content": assistant_reply})

    return assistant_reply

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            break

        response = chat_with_gpt(user_input)
        print("Sasha:", response)

        # The rest of your code for saving audio and playing it remains the same
        myobj = gTTS(text=response, lang='en', slow=False)

        myobj.save("response.mp3")

        os.system("response.mp3")

