import time

sessions = {}

def create_session(user_id):
    sessions[user_id] = {'data': {}, 'login_time': time.time()}

def login_user(user_id):
    if user_id in sessions:
        sessions[user_id]['login_time'] = time.time()
    else:
        create_session(user_id)

def is_session_active(user_id, timeout):
    """
    Returns True if the session exists and the time elapsed 
    is less than the timeout (in seconds).
    """
    if user_id not in sessions or sessions[user_id]['login_time'] is None:
        return False
    
    current_time = time.time()
    login_time = sessions[user_id]['login_time']
    
    return (current_time - login_time) < timeout

login_user("user123")
print(is_session_active("user123", 3600)) # True (created just now)