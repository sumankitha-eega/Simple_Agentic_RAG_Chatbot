from data import documents

def retrieve(query):
    
    
    best_doc = None
    best_score = 0

    for doc in documents:
        text = doc["text"].lower()
        

        score = sum(1 for word in query.lower().split() if word in text)
            
            
            
        if score > best_score:
            best_score = score
            best_doc = doc["text"]
            

    if best_score == 0:
        return []
    return [best_doc]