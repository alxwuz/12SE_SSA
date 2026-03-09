import re
def validate_username(username):
    return re.fullmatch(r'^[a-zA-Z][\w.]{4,19}', username) is not None

print(validate_username('user_1')) # True
