"""Shared cleanup for security API tests."""

from app import db


def purge_sec_test_artifacts() -> None:
    """Remove documents and conversations created by sec_test_* users."""
    with db.get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id FROM users WHERE username LIKE 'sec_test_%'"
            )
            user_ids = [str(row[0]) for row in cur.fetchall()]

    for user_id in user_ids:
        with db.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT id FROM documents
                    WHERE uploaded_by_user_id = %s
                    """,
                    (user_id,),
                )
                doc_ids = [str(row[0]) for row in cur.fetchall()]

        for doc_id in doc_ids:
            db.hard_delete_document(doc_id)

        with db.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "DELETE FROM conversations WHERE started_by_user_id = %s",
                    (user_id,),
                )
            conn.commit()
