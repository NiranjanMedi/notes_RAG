from db.connection import get_db_connection, return_db_connection

class Docs:

    def add_doc(self, page_content, metadata):
        conn = get_db_connection()

        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO docs(page_content, metadata) VALUES (%s, %s) RETURNING doc_id", (page_content, metadata)
            )
            doc_id = cursor.fetchone()[0]
            conn.commit()
            cursor.close()

        finally:
            return_db_connection(conn)

        return doc_id
    
    def retrieve_doc(self, doc_id):
        conn = get_db_connection()
        
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM docs WHERE doc_id = %s", (doc_id)
            )
            doc = cursor.fetchone()
            cursor.close()
        finally:
            return_db_connection(conn)

        return doc