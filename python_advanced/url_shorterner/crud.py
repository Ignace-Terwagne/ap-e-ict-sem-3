from sqlite3 import Cursor
from database import get_cursor

def add_short_url( code : str, url: str) -> None:
    with get_cursor() as cursor:
        cursor.execute("INSERT INTO shortUrls (code, url) VALUES (?,?)", (code, url) )

def get_original_url(code : str) -> str | None:
    with get_cursor() as cursor:
        cursor.execute("SELECT url FROM shortUrls WHERE code = ?", (code,))
        result = cursor.fetchone()
        if result:
            return result[0]
        return None
    return None

def get_codes() -> list[str]:
    with get_cursor() as cursor:
        cursor.execute("SELECT code FROM shortUrls")
        results = cursor.fetchall()
        return [row[0] for row in results]
    return []

