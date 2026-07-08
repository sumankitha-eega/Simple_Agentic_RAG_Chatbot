from retriever import retrieve
from generator import generate_answer

def agent(query):
    results = retrieve(query)
    return generate_answer(results)