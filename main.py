import auth, assessment, scoring, classification

def run_app():
    auth.register("user1", "pass123")
    
    if auth.login("user1", "pass123"):
        data = assessment.get_user_responses()
        if assessment.validate_data(data):
            score = scoring.calculate_wellness_score(data)
            risk = classification.get_risk_category(score)
            print(f"Score: {score}/100 | Resultat: {risk}")

if __name__ == "__main__":
    run_app()