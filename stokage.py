import sqlite3

def creer_base():
    conn = sqlite3.connect("miampy.db")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS cartes (nom TEXT, solde INTEGER)")
    conn.commit()
    conn.close()

def sauvegarder_carte(nom, solde):
    conn = sqlite3.connect("miampy.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO cartes VALUES (?, ?)", (nom, solde))
    conn.commit()
    conn.close()
