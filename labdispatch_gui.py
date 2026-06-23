import tkinter as tk
import pg8000


def praxen_laden():
    try:
        # Verbindung zur PostgreSQL-Datenbank aufbauen
        verbindung = pg8000.connect(
            host="localhost",
            database="labdrive_db",  # Die Datenbank auf dem Server behält den Namen
            user="postgres",
            password="admin",  # Falls du 'admin' gewählt hast, sonst dein Passwort
            port=5432,
        )

        cursor = verbindung.cursor()
        cursor.execute("SELECT name, adresse FROM kunden_praxen;")
        ergebnisse = cursor.fetchall()

        text_anzeige = ""
        for reihe in ergebnisse:
            text_anzeige += f"Praxis: {reihe[0]} - Ort: {reihe[1]}\n"

        info_label.config(text=text_anzeige)

        cursor.close()
        verbindung.close()

    except Exception as fehler:
        info_label.config(text=f"Fehler: {fehler}")


# Hauptfenster für Lab Dispatch initialisieren
fenster = tk.Tk()
fenster.title("Lab Dispatch")
fenster.geometry("500x400")

# UI-Elemente
ueberschrift = tk.Label(
    fenster, text="Lab Dispatch", font=("Arial", 16, "bold")
)
ueberschrift.pack(pady=20)

button = tk.Button(fenster, text="Praxen laden", command=praxen_laden)
button.pack(pady=10)

info_label = tk.Label(fenster, text="", font=("Arial", 10), justify="left")
info_label.pack(pady=20)

fenster.mainloop()