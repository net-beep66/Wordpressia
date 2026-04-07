import os
from dotenv import load_dotenv
import mysql.connector


class MySQLService:
    """
    Service d'accès à MySQL.
    Si la connexion échoue, MySQL est désactivé proprement
    sans bloquer l'application.
    """

    def __init__(
        self,
        host: str | None = None,
        user: str | None = None,
        password: str | None = None,
        database: str | None = None,
    ) -> None:
        load_dotenv()

        host = host or os.getenv("DB_HOST")
        user = user or os.getenv("DB_USER")
        password = password or os.getenv("DB_PASSWORD")
        database = database or os.getenv("DB_NAME")

        # Si une variable manque → MySQL désactivé
        if not host or not user or not password or not database:
            print("[MySQL] Configuration incomplète → MySQL désactivé")
            self.conn = None
            return

        try:
            self.conn = mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database,
            )
            print("[MySQL] Connexion réussie")
        except Exception as e:
            print(f"[MySQL] Connexion impossible → MySQL désactivé ({e})")
            self.conn = None

    def query(self, sql: str):
        """
        Exécute une requête SQL si MySQL est actif.
        """
        if not self.conn:
            raise RuntimeError("MySQL n'est pas disponible")

        cursor = self.conn.cursor(dictionary=True)
        cursor.execute(sql)
        rows = cursor.fetchall()
        cursor.close()
        return rows
