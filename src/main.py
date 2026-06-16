from graph import app

chat_history = []

while True:
    question = input("\nPosez votre question ou tapez 'exit' : ")

    if question.lower() == "exit":
        print("Fin de la conversation.")
        break

    result = app.invoke({
        "question": question,
        "decision": "",
        "documents": [],
        "answer": "",
        "verification": "",
        "chat_history": chat_history
    })

    chat_history = result["chat_history"]

    print("\n===== DECISION =====")
    print(result["decision"])

    print("\n===== REPONSE =====")
    print(result["answer"])

    print("\n===== VERIFICATION =====")
    print(result["verification"])