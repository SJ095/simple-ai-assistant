from openai import OpenAI
from dotenv import load_dotenv
import os


load_dotenv()  # Load environment variables from .env file

#  here base url is passed to the OpenAI client to connect to the local server(of ollama) running on port 
#  here api_key is passed to the OpenAI client just for formatting purpose, it is not used for authentication in this case
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

#  array to store the conversation history between the user and the assistant
messages=[] 
messages.append(
    {
        "role": "system", 
        "content": "You are a helpful assistant that answers questions within 10 words always."
    }
)

# here it tells that model is used for generating the response to the user prompt "Hello LLM. and the response is stored in the variable response"
while True:
    user_input = input("\nYou:")

    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break

    messages.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    messages.append({"role": "assistant", "content": response.choices[0].message.content})

    print("Assistant:" + response.choices[0].message.content)
# ollama sends response in json and openAi client converts it to python object with name ChatCompletion