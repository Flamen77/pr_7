from abc import ABC, abstractmethod

class MessageSender(ABC):
    @abstractmethod
    def send_message(self, message):
        pass

class EmailSender(MessageSender):
    def send_message(self, message):
        return f"Sending email: {message}"

class SMSSender(MessageSender):
    def send_message(self, message):
        return f"Sending SMS: {message}"

class NotificationService:
    def __init__(self, sender: MessageSender):
        self.sender = sender
    
    def send_notification(self, message):
        return self.sender.send_message(message)

class Database(ABC):
    @abstractmethod
    def save(self, data):
        pass

class MySQLDatabase(Database):
    def save(self, data):
        return f"Saving to MySQL: {data}"

class PostgreSQLDatabase(Database):
    def save(self, data):
        return f"Saving to PostgreSQL: {data}"

class UserRepository:
    def __init__(self, database: Database):
        self.database = database
    
    def save_user(self, user_data):
        return self.database.save(user_data)