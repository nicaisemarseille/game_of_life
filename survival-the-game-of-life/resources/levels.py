import json
import resources.ennemy as ennemy
import numpy as np

def add_user(user):
    users = get_users()
    try :

        if users[user['username']]['password'] != user["password"]:
            return False
        else:
            username = user.pop('username')
            users[username] = user
            with open('resources/database/users.json', 'w') as f:
                json.dump(users, f)
                f.close()
                return True
    except:
        username = user.pop('username')
        users[username] = user
        with open('resources/database/users.json', 'w') as f:
            json.dump(users, f)
            f.close()
        return True



def get_users():
    with open("resources/database/users.json", "r")as f:
        try:
            users = json.load(f)
        except:
            users = {}
        f.close()
    return users

def get_user(username):
    with open("resources/database/users.json", "r") as f:
        users = json.load(f)
    return users[username]

def get_levels(username):
    data = get_user(username)
    return data['levels']

def load_levels() -> dict:
    with open("resources/database/levels.json", "r") as f:
        levels = json.load(f)
        f.close()
    return levels

def load_level(level: int)->dict:
    with open("resources/database/levels.json", "r") as f:
        l = json.load(f)[str(level)]
        f.close()
    return {
        "points": l["points"],
        "guns": {key: np.array(l['guns'][key]) for key in l['guns']},
        "univers": np.array(l['univers'])
    }

def add_level(level):
    levels = load_levels()

    try:
        max_key = max([int(c) for c in list(levels.keys())])

    except:
        max_key = -1
    with open('resources/database/levels.json', "w") as f:
        levels[f"{max_key+1}"] = level
        json.dump(levels, f)
        f.close()

def remove_level(key: int):
    levels = load_levels()
    levels.pop(str(key))
    with open('resources/database/levels.json', "w") as f:
        json.dump(levels, f)
        f.close()
