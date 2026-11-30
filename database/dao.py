from database.DB_connect import DBConnect
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_filiali():  #restituisce la lista di tutte le filiali presenti nel database
        cnx= DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * FROM filiale"""
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(
                    id=row["id"],
                    codice=row["codice"],
                    nome=row["nome"],
                    citta=row["citta"],
                    provincia=row["provincia"],
                    latitudine=row["latitudine"],
                    longitudine=row["longitudine"]
                )
                result.append(filiale)
        except Exception as e:
            print(f"errore durante la query get_all_filiali: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result


    @staticmethod
    # aggrega i bonifici tra coppie di filiali in entrambi le direzioni (A->B e B->A)
    #e restituisce la somma degli importi e il numero totale di bonifici per coppia
    def get_collegamenti():
        cnx= DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database")
            return None

        cursor = cnx.cursor(dictionary=True)
        query= """SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS f1,
                          GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2,
                          SUM(importo) AS somma_importi,
                          COUNT(*) AS num_bonifici
                   FROM bonifico
                   WHERE id_filiale_origine != id_filiale_destinazione
                   GROUP BY LEAST(id_filiale_origine, id_filiale_destinazione),
                     GREATEST(id_filiale_origine, id_filiale_destinazione)"""
        try:
            cursor.execute(query)
            for row in cursor:
                result.append({
                    "f1": row["f1"],
                    "f2": row["f2"],
                    "somma_importi": float(row["somma_importi"]),
                    "num_bonifici": int(row["num_bonifici"])
                })
        except Exception as e:
            print(f"errore durante la query get_collegamenti: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result