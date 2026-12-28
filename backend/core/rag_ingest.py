from db.session import SessionLocal
from core.rag_documents import build_employee_documents
from core.rag_store import get_vector_store


def index_employees():
    with SessionLocal() as db:
        documents = build_employee_documents(db)

    if not documents:
        print("No employees found. Nothing indexed.")
        return

    store = get_vector_store()

    ids = [
        f"employee:{doc.metadata['employee_id']}"
        for doc in documents
    ]

    store.add_documents(documents=documents, ids=ids)

    print(f"Successfully indexed {len(documents)} employees.")


if __name__ == "__main__":
    index_employees()