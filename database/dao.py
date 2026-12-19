from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotta import Rotta


class DAO:

    @staticmethod
    def get_magazzini():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        result = []

        query = """
            SELECT *
            FROM magazzino
        """

        cursor.execute(query)

        for row in cursor:
            result.append(Magazzino(**row))

        cursor.close()
        conn.close()

        return result

    @staticmethod
    def get_rotte(anno):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        result = []

        query = """
            SELECT *
            FROM rotta
            WHERE anno <= %s
        """

        cursor.execute(query, (anno,))

        for row in cursor:
            row["distanza"] = float(row["distanza"])
            result.append(Rotta(**row))

        cursor.close()
        conn.close()

        return result

