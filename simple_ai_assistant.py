from openai import OpenAI

#  here base url is passed to the OpenAI client to connect to the local server(of ollama) running on port 11434
#  here api_key is passed to the OpenAI client just for formatting purpose, it is not used for authentication in this case
client = OpenAI(
    base_url="http://127.0.0.1:11434/v1",
    api_key="YOUR_API_KEY"
)

# here it tells that model qwen3:0.6b is used for generating the response to the user prompt "Hello LLM. and the response is stored in the variable response"
response = client.chat.completions.create(
    model="qwen3:0.6b",
    messages=[
        {"role": "user", "content": "Hello LLM."}
    ]
)
print("Response from the LLM:")
print(response.choices[0].message.content)
# ollama sends response in json and openAi client converst it to python object with name ChatCompletion