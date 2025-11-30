# Borbás János
# I2R2XR

# EGÉSZSÉGKALULÁTOR_APP

A projektfeladatom egy olyan alkalmazás, amely a felhasználó által egy grafikus felületen megadott adatokból a következőket számoítja ki:
    - BMI
    - BMR index 
    - ideális testsúly

A felhasználónak a következő adatokat adja meg:
    - testtömeg
    - magasság
    - életkor
    - nem

A számítások után a program a megadott és számított adatokat egy SQLite adatbázis táblájába menti automatikusan.
A számítás eredménye megjelenik a grafikus felületen.


MODULOK ÉS FÜGGVÉNYEK

1. egeszseg_modul.py:
    Az egészségügyi számításokat végző függvények találhatóak itt:
        - bmi(suly, magassag)
            BMI kiszámítása.
        - bmr(suly, magassag, kor, neme)
            BMR index kiszámítása.
        - idealis_testsuly(magassag, neme)
            Ideális testsúly kiszámítása.

2. szemelyi_adatok.py
    Az eredményfromázó függvényt és az adatokat kezelő osztályt tartalmazza:
        - BjEgeszsegProfil osztály:
            Egy személy adatait tárolja (súly, magasság, kor, nem). 
        - bj_forma_ertek(profil, bmi, bmr, idealis_testsuly)
             Formázott szöveget készít a megjelenítéshez.

3. gui.py
    A Tkinter alapú felhasználói felületet tartalmazza:
        - Űrlapmezők létrehozása
        - szamitas() belso függvény:
            - adatbekérés/ellenőrzés
            - számítások meghívása
            - eredmény megjelenítése
            - adatbázisba mentés
        - Gombok: Számítás, Kilépés

4. db.py
    Az SQLite adatbázis kezelésért felel:
        - init_db()
            Létrehozza az adatbázist és az "egeszseg" taáblát.
        - mentes_adat(testtomeg, magassag, kor, neme, bmi, bmr, idealis_testsuly)
            Elmenti a felhasználó által megadott adatokat és a hozzá tartozó számítás eredményeit a táblába.

5. main.py
    Az alkalmazás belépési pontja:
        - Adatbázis inicializálása
        - Fő Tkinter ablak indítása
        - GUI felépítése (build_ui)
        - Fő ciklus futtatása

OSZTÁLY

1. BjEgeszsegProfil
    Egy személy egészségprofiljának tárolása:
        - suly
        - magassag
        - kor
        - neme