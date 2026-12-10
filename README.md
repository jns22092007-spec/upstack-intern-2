# upstack-intern-2

RETRIEVAL-AUGMENTED GENERATION (RAG)

Document-Based Question Answering System

Internship: UpStartInterns
Task: Task 03 – Retrieval-Augmented Answers
Programming Language: Python
Development Platform: Programiz Online Python Compiler

1. Abstract

The Retrieval-Augmented Generation (RAG) project is a document-based question-answering system developed using Python. It retrieves relevant information from a given document and provides answers based on the available content. It divides documents into smaller chunks, creates numerical word-frequency representations, and retrieves relevant passages based on user questions. It also displays the source of the retrieved information and provides an appropriate response when information is unavailable.

2. Problem Statement

Users may need to find specific information from large documents. Searching manually takes time and effort. This project aims to simplify document searching by automatically retrieving relevant information and displaying answers with their sources.

3. Proposed Solution

The proposed system uses a basic Retrieval-Augmented Generation workflow to:

- Store document information.
- Divide documents into smaller chunks.
- Create numerical representations of text.
- Retrieve relevant passages based on questions.
- Display answers with source information.
- Handle questions when information is unavailable.

4. Technologies Used

- Python
- Programiz Online Python Compiler
- Python Dictionaries
- String Processing
- Basic Word-Frequency Embeddings

5. Workflow

1. Create a sample document.
2. Divide the document into smaller chunks.
3. Generate numerical word-frequency representations.
4. Retrieve relevant passages using keyword matching.
5. Generate answers from retrieved passages.
6. Display the source chunk.
7. Display an unavailable-information message when no matching information is found.

6. Main Features

- Document chunking.
- Numerical text representations.
- Relevant passage retrieval.
- Question-answering functionality.
- Source identification.
- Unavailable-information handling.

7. Sample Test Cases

Question| Expected Result
What is Python?| Python information
What is Java?| Java information
What is SQL?| SQL information
Who invented Python?| Information unavailable

8. Expected Outcome

The project successfully demonstrates a basic document-based question-answering system. It retrieves matching passages, displays answers with source chunk numbers, and handles questions that cannot be answered using the provided document.

9. Conclusion

This project demonstrates the basic working process of Retrieval-Augmented Generation using Python. It helps users retrieve information from documents easily and understand how document chunking, numerical representations, and retrieval work together.

10. Future Enhancements

- Support PDF document uploads.
- Use advanced semantic embedding models.
- Integrate a vector database.
- Develop a user-friendly web interface.
- Integrate a generative AI model for natural-language answers.

Note: This implementation is an educational RAG prototype using keyword-based retrieval and word-frequency representations. It does not currently use a pretrained semantic embedding model or an external generative AI model.