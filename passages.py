def peut_passer(carte_solde, prix, deja_passe):
    if deja_passe:
        return "Refuse : deja passe"
    if carte_solde < prix:
        return "Refuse : solde insuffisant"
    return "Accepte"