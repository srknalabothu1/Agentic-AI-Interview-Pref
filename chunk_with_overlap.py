
def chunk_with_overlap(text, chun_size=5, overlap=2):

    if len(text) == 0:
        raise ValueError("Texts size issue")

    if chun_size <= 0 or chun_size <= overlap or overlap <= 0:
        raise ValueError("Overlap error")

    words= text.split()

    chunks=[]

    start=0

    while start < len(words):

        end= start+chun_size

        chunk= words[start:end]

        chunks.append(" ".join(chunk))

        if end >= len(words):
            break

        start=end-overlap

    return chunks


text = "A B C D E F G H I J K"
print(chunk_with_overlap(text))