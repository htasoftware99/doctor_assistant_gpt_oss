import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
import warnings
warnings.filterwarnings("ignore")

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7,
    groq_api_key=groq_api_key
)

memory = ConversationBufferMemory(return_messages=True)
conversation = ConversationChain(llm = llm, memory = memory, verbose = False)

name = input("What is your name? ")
age = input("How old are you? ")


intro = (
    f"You are a medical assistant. The patient’s name is {name}, and they are {age} years old. "
    "They want to talk about their health concerns. "
    "Give polite, careful, and age-appropriate advice. Address them by their name."
)

memory.chat_memory.add_user_message(intro)
print("Hello, I’m your medical assistant. How can I help you today?")

while True:
    user_msg = input(f"{name}: ")
    if user_msg.lower() == "quit":
        print("I’m glad I could help. Take care and see you next time.")
        break

    # Generate response and store it in memory
    reply = conversation.predict(input=user_msg)
    print(f"Medical Assistant: {reply}")

    # Print memory (for debugging)
    print("\nMemory:")
    for idx, m in enumerate(memory.chat_memory.messages, start=1):
        print(f"{idx:02d}. {m.type.upper()}: {m.content}")
    print("------------------\n")