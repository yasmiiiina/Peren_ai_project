def calculate_wellness_score(user_data):

    piliers = user_data["piliers"]
    
   
    total_score = sum(piliers.values())
    global_score = total_score / len(piliers)
    
    return round(global_score, 2)