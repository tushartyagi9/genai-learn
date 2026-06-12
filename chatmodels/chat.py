from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import ChatMistralAI

model=ChatMistralAI(model="mistral-small-2603", temperature=0.9, max_tokens=100)


messages=[

]
print("---------Welcome to chatbot, press 0 to exit--------")
while True:
    prompt=input("You: ")
    messages.append(prompt)
    response=model.invoke(messages)
    messages.append(response.content)

    if(prompt=="0"):break

    print("Bot: ",response.content)