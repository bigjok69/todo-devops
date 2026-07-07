def test_ajout_tache():
    taches = ["Apprendre Git"]
    nouvelle_tache = "Découvrir DevOps"
    taches.append(nouvelle_tache)
    assert "Découvrir DevOps" in taches