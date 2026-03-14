def get_risk_category(score):
    if score >= 80:
        return "Risque Faible (En bonne santé)"
    elif score >= 50:
        return "Risque Modéré"
    else:
        return "Risque Élevé"