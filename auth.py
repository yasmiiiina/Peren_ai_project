users_db = {} 

def register(username, password):
    if username in users_db:
        print("Erreur: User deja kayn!")
        return False
    users_db[username] = password
    print(f"Compte pour {username} cree avec succes!")
    return True

def login(username, password):
    if username in users_db and users_db[username] == password:
        print(f"Bienvenue {username}!")
        return True
    else:
        print("Erreur: Username aw password ghalat!")
        return False