from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import HumanMessagePromptTemplate
from langchain_core.prompts import SystemMessagePromptTemplate
from langchain_anthropic import ChatAnthropic
from langchain.messages import HumanMessage, AIMessage
import os
from dotenv import load_dotenv
load_dotenv()

class Chatbot():
    def __init__(self):
        self.chat_history = []
        self.chat_model = ChatAnthropic(model="claude-haiku-4-5-20251001")
        self.system_message = "You are a helpful assistant."
        self.prompt_template = ChatPromptTemplate.from_messages([
            SystemMessagePromptTemplate.from_template(self.system_message),
            HumanMessagePromptTemplate.from_template("Context: {context}\n\nUser Input: {user_input}")
        ])

    def generate_response(self, user_input, context = ""):
        # Code to generate response based on user input and chat history
        message = self.prompt_template.format_messages(context=context, user_input=user_input)
        response = self.chat_model.invoke(message)
        self.chat_history.append(HumanMessage(content=user_input))
        self.chat_history.append(AIMessage(content=response.content))
        return response.content
    
    def clear_chat_history(self):
        self.chat_history = []



