from RAGChatbot import RAGChatbot


chatbot = RAGChatbot()
chatbot.upload_document("example.pdf")

user_input = "What is the main topic of the document?"
response = chatbot.process_user_input(user_input)
print("User Input:", user_input)
print("Chatbot Response:", response)