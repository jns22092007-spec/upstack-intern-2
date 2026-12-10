
# ==========================================
# TASK 03: RETRIEVAL AUGMENTED GENERATION
# DOCUMENT QUESTION ANSWERING SYSTEM
# ==========================================

# STEP 1: CREATE SAMPLE DOCUMENT

document = """
Python is a popular programming language.
Python is easy to learn and use.

Java is an object-oriented programming language.
Java is used to develop applications.

SQL is used to manage databases.
SQL helps to store and retrieve information.

Artificial Intelligence allows machines
to perform tasks that require human intelligence.
"""

print("RAG SYSTEM STARTED SUCCESSFULLY!")


# STEP 2: DOCUMENT CHUNKING

chunks = document.strip().split("\n\n")

print("\nDOCUMENT CHUNKING COMPLETED")

for i, chunk in enumerate(chunks):
    print("Chunk", i + 1, ":", chunk)


# STEP 3: CREATE EMBEDDINGS

def create_embedding(text):
    words = text.lower().split()
    embedding = {}

    for word in words:
        word = word.strip(".,!?")
        embedding[word] = embedding.get(word, 0) + 1

    return embedding


embeddings = []

for chunk in chunks:
    embeddings.append(create_embedding(chunk))

print("\nEMBEDDINGS CREATED SUCCESSFULLY!")


# STEP 4: RETRIEVE RELEVANT PASSAGE

def retrieve(question):

    question_words = question.lower().split()

    scores = []

    for embedding in embeddings:

        score = 0

        for word in question_words:
            word = word.strip(".,!?")

            if word not in ["what", "is", "the", "a", "an", "who", "how", "where", "tell", "me", "about"]:
                score += embedding.get(word, 0)

        scores.append(score)

    best_score = max(scores)

    if best_score == 0:
        return None, None

    best_index = scores.index(best_score)

    return chunks[best_index], best_index + 1


# STEP 5: GENERATE ANSWER

def generate_answer(question):

    passage, source = retrieve(question)

    if passage is None:
        print("\nANSWER: Sorry, information is not available.")
        print("SOURCE: No relevant passage found.")
    else:
        print("\nANSWER:", passage)
        print("SOURCE: Chunk", source)


# STEP 6: ASK QUESTIONS

print("\n================================")
print(" DOCUMENT QUESTION ANSWERING")
print("================================")

while True:

    question = input("\nEnter your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you for using RAG!")
        break

    generate_answer(question)
