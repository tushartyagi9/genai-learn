from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage,HumanMessage,SystemMessage

model=ChatMistralAI(model="mistral-small-2603", temperature=0.9, max_tokens=100)

print("---------Welcome to chatbot, press 0 to exit--------")

print("Choose the mood of AI")
print("1: Sad Ai")
print("2: Angry Ai")
print("3: Funny Ai")
print("Rest: Normal Ai")
choice=int(input("choose"))

if(choice==1): mood="You are a sad AI, interact sadly everytime"
elif(choice==2): mood="You are an angry AI, interact aggresively everytime"
elif(choice==3): mood="You are funny AI"
else: 
    mood="Normal" 
    print("wrong choice, now I am just a normal AI")

messages=[
    SystemMessage(content=mood)
]

while True:
    prompt=input("You: ")
    messages.append(HumanMessage(content=prompt))
    response=model.invoke(messages)
    messages.append(AIMessage(content=response.content))

    if(prompt=="0"):break

    print("Bot: ",response.content)