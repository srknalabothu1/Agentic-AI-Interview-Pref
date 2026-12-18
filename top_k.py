#Retrieve Top-K documents with threshold filtering
#Interviewer: Return the top three documents having a similarity score greater than or equal to 0.80.
""" Input: documents = [
    {"id": 1, "score": 0.95},
    {"id": 2, "score": 0.65},
    {"id": 3, "score": 0.89},
    {"id": 4, "score": 0.91},
    {"id": 5, "score": 0.78}
]"""

import heapq



def retrive_top_chunks(documents, k=3, thresold=0.8):

    filtered= (
        doc for doc in documents
        if doc["score"] >= thresold
    )
    return heapq.nlargest(k, filtered, key=lambda doc:doc["score"])

documents = [
    {"id": 1, "score": 0.95},
    {"id": 2, "score": 0.65},
    {"id": 3, "score": 0.89},
    {"id": 4, "score": 0.91},
    {"id": 5, "score": 0.78}
]



results= retrive_top_chunks(documents)

print(results)



