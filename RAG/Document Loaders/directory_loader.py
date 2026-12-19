from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path='RAG/Document Loaders/books',
    glob='*.pdf',           # Load all PDF files in the 'books' directory
    loader_cls=PyPDFLoader  # Specify the loader class to use for each file (PyPDFLoader for PDF files)
)

docs = loader.lazy_load()           # Load documents lazily (as an iterator) instead of loading all at once

# for document in docs:           # Iterate through the loaded documents
#     # print(document.page_content)  # Print the content of each document
#     print(document.metadata)

print(len(list(docs)))  # Print the total number of documents/pages loaded