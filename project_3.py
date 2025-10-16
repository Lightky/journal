from datetime import datetime

def ajouter_note():
    note = input("Ecris ta note : ")
    date = datetime.now().strftime("%d/%m/%Y %H:%M")
    with open("journal.tkt", "a", encoding="utf-8") as fichier:
        fichier.write(f"[{date}] {note}\n")
    print("✅ Ta note a été enregistrée !")

def lire_notes():
    try:
        with open("journal.txt", "r", encoding="utf-8") as fichier:
            contenu = fichier.read()
            if contenu.strip() == "":
                print("🕳️ Ton journal est encore vide.")
            else:
                print("\n--- 📔 TES NOTES ---")
                print(contenu)
                print("-------------------\n")
    except FileNotFoundError:
        print("⚠️ Le fichier 'journal.txt' n'existe pas encore. Ajoute une note d'abord !")

def menu():
    while True:
        print("\n === 📓 JOURNAL AUTOMATIQUE ===")
        print("1. Ajouter une note")
        print("2. Lire toutes les notes")
        print("3. Quitter")

        choix = input("Choisis une option (1-3) : ")

        if choix == "1":
            ajouter_note()
        elif choix == "2":
            lire_notes()
        elif choix == "3":
            print("👋 A bientôt, et continue d'écrire tes pensées !")
            break
        else:
            print("❌ Option invalide, essaie encore.")

# Lancement du programme
menu()