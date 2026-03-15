from database2 import database_connection

def add_info(isci_ad, isci_maas, dep_id):
    conn = database_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO isciler (isci_ad, isci_maas,dep_id) VALUES (:1, :2, :3)",
            (isci_ad, isci_maas, dep_id)
        )
        conn.commit()
        return True
    except:
        return False
    finally:
        cursor.close()
        conn.close()