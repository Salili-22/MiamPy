class Service:
    def __init__(self, date, moment, prix=500):
        self.date = date  # exemple : "2026-12-10"
        self.moment = moment  # "midi" ou "soir"
        self.prix = prix
        self.liste_passages = []

    def ajouter_passage(self, nom_etudiant):
        if nom_etudiant in self.liste_passages:
            return "Refuse : carte deja passee pour ce service"
        self.liste_passages.append(nom_etudiant)
        return "Passage accepte"
