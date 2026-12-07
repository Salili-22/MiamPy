class Carte:
    def __init__(self, nom_etudiant, solde=0):
        self.nom_etudiant = nom_etudiant
        self.solde = solde

    def recharger(self, montant):
        if montant <= 0:
            return "Erreur : la recharge doit être positive"
        if montant > 10000:
            return "Erreur : recharge maximum 10000F"
        self.solde += montant
        return f"Recharge reussie. Nouveau solde : {self.solde}F"