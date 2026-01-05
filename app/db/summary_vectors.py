from db.connection import get_db_connection, return_db_connection

class Summary_vectors:

    def insert_vector(self, doc_id, embedding):
        conn = get_db_connection()

        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO summary_vectors(doc_id, embedding) VALUES (%s, %s)", (doc_id, embedding)
            )
            conn.execute()
            cursor.close()

        finally:
            return_db_connection(conn)

    def get_vector(self, query_embedding, vector_embedding):
        pass
