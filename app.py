def afficher_taches(taches):
    for tache in taches:
        print("- " + tache)
def ajouter_tache(taches, nouvelle_tache):
    taches.append(nouvelle_tache)
    return taches
taches = ["Apprendre Git", "Comprendre DevOps", "Créer un pipeline CI/CD"]
taches = ajouter_tache(taches, "Faire un commit propre")

afficher_taches(taches)