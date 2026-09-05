import psycopg
from psycopg import Connection
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_book(book: dict) -> dict:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1_000, chunk_overlap=0, separators=["\n"]
    )
    for review in book["reviews"]:
        review["chunks"] = splitter.split_text(review["text"])
    return book


def connect() -> Connection:
    return psycopg.connect(
        host="localhost",
        port=5432,
        dbname="books",
        user="user",
        password="passwd",
    )


if __name__ == "__main__":
    with connect() as connection, connection.cursor() as cursor:
        cursor.execute("SELECT current_database(), current_user")
        database_name, user_name = cursor.fetchone()

    print(f"Connected to {database_name} as {user_name}")
