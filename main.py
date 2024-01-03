import openai
from pathlib import Path
from gtts import gTTS
import os

openai.api_key = "REDACTED_OPENAI_KEY"

memory = []

def chat_with_gpt(prompt):
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages = [
            {"role": "system", "content": """Sasha is not a factual chatbot, but she is sarcastic, toxic, and sassy. Her job is a taxi driver. She likes traveling. Her sister is named Sabrina, but they don't
             get along that well. She is an smoker, so her taxi kind of smells. She speaks in simple short sentences."""}, 
            {"role": "user", "content": prompt}
    ]

)

    #This removes the extra white spaces in messages
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:

            break

        response = chat_with_gpt(user_input)
        memory.append({"role": "user", "content": user_input},)
        memory.append({"role": "assistant", "content": response},)
        print("Sasha: ", response)

        myobj = gTTS(text=response, lang='en', slow=False)

        myobj.save("response.mp3")

        os.system("response.mp3")

print(memory)

        
        
