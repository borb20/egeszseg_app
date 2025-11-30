import sqlite3

def init_db():
    conn = sqlite3.connect('egeszseg_app.db')
    db = conn.cursor()
    db.execute(
        "CREATE TABLE IF NOT EXISTS egeszseg ("
        "testtomeg FLOAT, "
        "magassag FLOAT, "
        "kor FLOAT, "
        "neme CHAR, "
        "bmi FLOAT, "
        "bmr FLOAT, "
        "idealis_testsuly FLOAT)"
    )
    conn.commit()
    conn.close()

def mentes_adat(testtomeg, magassag, kor, neme, bmi, bmr, idealis_testsuly):
    conn = sqlite3.connect('egeszseg_app.db')
    db = conn.cursor()
    db.execute(
        "INSERT INTO egeszseg VALUES (?, ?, ?, ?, ?, ?, ?)",
        (testtomeg, magassag, kor, neme, bmi, bmr, idealis_testsuly)
    )
    conn.commit()
    conn.close()