from langchain_groq import ChatGroq
llm = ChatGroq(
    model="qwen/qwen3-32b",
    temperature=0.3
)

# response=llm.invoke("2+2")
# response.content

history=[]
while True:
    query=input("user: ")
    if query.lower() in ["exit", "quit", "bye"]:
        print("Good Bye 👋 ")
        break
    
    history.append({"role":"user", "content": query})
    print("user ", query)
    
    res=llm.invoke(history)
    history.append({"role":"ai", "content":res.content})
    print("AI: ", res.content, "\n")
        