def check_api_key(key):
    valid_keys = ["key1", "key2", "mysecret"]
    
    if key in valid_keys:
        return True
    else:
        return False

print(check_api_key("wrongkey"))  # False
print(check_api_key("key1"))      # True