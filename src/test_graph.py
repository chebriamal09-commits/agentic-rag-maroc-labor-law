from graph import app

result = app.invoke({
    "question": "Quels sont les congés annuels ?",
    "documents": []
})

print(result)