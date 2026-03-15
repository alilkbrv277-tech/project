from database2 import database_connection

def sort_salary_desc():
    conn = database_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, isci_ad, isci_maas, dep_id
        FROM isciler
        ORDER BY isci_maas DESC
    """)

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    cursor.close()
    conn.close()