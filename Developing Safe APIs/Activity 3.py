def get_username(data):
    try:
        return data['username']
    except KeyError:
        return "Error: Missing username"
    except Exception:
        return "Error: Invalid data"

print(get_username({}))
print(get_username({'username': 'Sam'})) 