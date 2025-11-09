class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

class UserManager:
    def create_user(self, name, email):
        return User(name, email)
    
    def update_user(self, user, name=None, email=None):
        if name:
            user.name = name
        if email:
            user.email = email
    
    def delete_user(self, user):
        user.name = ""
        user.email = ""