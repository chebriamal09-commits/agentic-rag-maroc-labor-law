from tools import search_documents

question = "Quels sont les congés annuels ?"

docs = search_documents(question)

for i, doc in enumerate(docs):
    print(f"\n----- Document {i+1} -----\n")
    print(doc.page_content[:1000])