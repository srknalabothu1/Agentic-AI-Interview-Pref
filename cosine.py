#Calculate cosine similarity without using an AI framework
#Interviewer: Given a user query embedding and multiple document embeddings, identify the most relevant document.

#query = [1, 2, 3]
import math

"""documents = {
    "doc1": [1, 2, 3],
    "doc2": [2, 1, 0],
    "doc3": [3, 2, 1]
}"""

#Expected Output

"""doc1: 1.0000
doc3: 0.7143
doc2: 0.4781"""

"""cosine formual = A*B / ||A|| ||B||"""

documents = {
    "doc1": [1, 2, 3],
    "doc2": [2, 1, 0],
    "doc3": [3, 2, 1]
}
query = [1, 2, 3]

def cosine_similarity(a,b):

    if len(a) != len(b):
        raise ValueError("Dimensions mismatch")

    dot_product= sum(x*y for x,y in zip(a,b))

    magnitude_a = math.sqrt(
        sum(x * x for x in a)
    )

    magnitude_b = math.sqrt(
        sum(y * y for y in b)
    )

    if magnitude_a == 0 or magnitude_b == 0 :
        return 0.0
    return dot_product/(magnitude_a * magnitude_b) 

results=[]

for doc_id, embedding in documents.items():
    score= cosine_similarity(query,embedding)

results.append((doc_id,score))

print(f"results {results}")

results.sort(key=lambda item:item[1], reverse=True)

for doc_id, score in results:
    print(f"{doc_id} : {score:4f}")


