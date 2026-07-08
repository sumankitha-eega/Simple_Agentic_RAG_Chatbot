from agent import agent
print("Simple Agentic RAG Chatbot")
print("Type 'bye' to exit.\n")

while True:
    query = input("You: ")

    if query.lower() == "bye":
        print("Bye")
        break
    answer = agent(query)
    print("AI:",answer)


    print("-" * 40)