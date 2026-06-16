import time
from graph import app

questions = [

    # Questions simples
    "Qu'est-ce qu'un contrat de travail ?",
    "Qu'est-ce que le licenciement ?",
    "Quels sont les congés annuels ?",
    "Qu'est-ce que le salaire ?",
    "Qu'est-ce que la période d'essai ?",
    "Quels sont les droits du salarié ?",
    "Qu'est-ce qu'un employeur ?",
    "Qu'est-ce qu'une convention collective ?",
    "Qu'est-ce qu'un accident de travail ?",
    "Qu'est-ce qu'un congé payé ?",

    # Questions complexes
    "Quelle est la durée du congé annuel payé ?",
    "Quels sont les droits d'un salarié licencié ?",
    "Comment est organisé le congé annuel payé ?",
    "Quelle différence entre employeur et salarié ?",
    "Quelles sont les obligations de l'employeur ?",
    "Quels sont les recours en cas de licenciement abusif ?",
    "Comment le code du travail protège-t-il les salariés ?",
    "Quelles conditions doivent être respectées pendant la période d'essai ?",
    "Quels sont les droits liés aux accidents du travail ?",
    "Comment le système répond-il à une question absente des documents ?"
]

for q in questions:

    start = time.time()

    result = app.invoke({
        "question": q,
        "documents": [],
        "answer": "",
        "verification": "",
        "chat_history": []
    })

    end = time.time()

    print("=" * 60)
    print("Question :", q)
    print("Temps :", round(end - start, 2), "secondes")
    print("Vérification :", result["verification"])
    print("=" * 60)