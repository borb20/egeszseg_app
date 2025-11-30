import tkinter
from egeszseg_modul import bmi, bmr, idealis_testsuly
from szemelyi_adatok_bj import bj_forma_ertek, BjEgeszsegProfil
from db import mentes_adat
from tkinter import messagebox

def build_ui(root):
    frame = tkinter.Frame(root)
    frame.pack(padx=20, pady=20)

    tkinter.Label(frame, text="Testtömeg (kg):").grid(row=0, column=0)
    suly_entry = tkinter.Entry(frame)
    suly_entry.grid(row=0, column=1)

    tkinter.Label(frame, text="Magasság (cm):").grid(row=1, column=0)
    magassag_entry = tkinter.Entry(frame)
    magassag_entry.grid(row=1, column=1)

    tkinter.Label(frame, text="Életkor:").grid(row=2, column=0)
    kor_entry = tkinter.Entry(frame)
    kor_entry.grid(row=2, column=1)

    tkinter.Label(frame, text="Nem (F/N):").grid(row=3, column=0)
    neme_entry = tkinter.Entry(frame)
    neme_entry.grid(row=3, column=1)

    eredmeny_label = tkinter.Label(frame, text="", justify="left")
    eredmeny_label.grid(row=6, column=0, columnspan=2, pady=10)

    def szamitas():
        try:
            suly = float(suly_entry.get())
            magassag = float(magassag_entry.get())
            kor = float(kor_entry.get())
            neme = neme_entry.get().strip().upper()

            if neme not in ("F", "N"):
                messagebox.showerror("Hiba", "A neme csak F (férfi), vagy N (nő) lehet.")
                return

            if magassag <= 0:
                messagebox.showerror("Hiba", "A magasság nem lehet 0 vagy negatív.")

            profil = BjEgeszsegProfil(suly, magassag, kor, neme)

            bmi_ertek = bmi(suly, magassag)
            bmr_ertek = bmr(suly, magassag, kor, neme)
            idealis_testsuly_ertek = idealis_testsuly(magassag, neme)

            text = bj_forma_ertek(profil, bmi_ertek, bmr_ertek, idealis_testsuly_ertek)
            eredmeny_label.config(text=text)

            try:
                mentes_adat(suly, magassag, kor, neme, bmi_ertek, bmr_ertek, idealis_testsuly_ertek)
            except Exception as hiba:
                messagebox.showerror("Adatbázis hiba!", f"Nem sikerült menteni az adatot!\n\n{hiba}")
        except ValueError:
            messagebox.showerror("Hiba", "Kérlek számot adj meg minden mezőben!")
        except Exception as e:
            messagebox.showerror("Váratlan hiba", f"Váratlan hiba történt\n{e}")

    szamitas = tkinter.Button(frame, text="Számítás", command=szamitas)
    szamitas.grid(row=5, column=0, padx=10, pady=10)

    kilepes = tkinter.Button(frame, text="Kilépés", command=root.destroy, bg="red")
    kilepes.grid(row=5, column=1, padx=10, pady=10)