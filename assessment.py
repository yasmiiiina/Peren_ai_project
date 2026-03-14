def get_user_responses():
    return {
        "piliers": {
            "nutrition": 80,
            "sommeil": 70,
            "stress": 60
        }
    }

def validate_data(data):
    for val in data["piliers"].values():
        if not (0 <= val <= 100): return False
    return True