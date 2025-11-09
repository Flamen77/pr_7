from user import User, UserManager
from shape import Circle, Rectangle, AreaCalculator
from liskov_shapes import Square, Circle as LiskovCircle
from printer import SimplePrinter, SimpleScanner, MultiFunctionPrinter
from dependency import EmailSender, SMSSender, NotificationService, MySQLDatabase, PostgreSQLDatabase, UserRepository

print("=== SRP ===")
user_manager = UserManager()
user = user_manager.create_user("John", "john@example.com")
print(f"Created user: {user.name}, {user.email}")
user_manager.update_user(user, name="John Updated")
print(f"Updated user: {user.name}")

print("\n=== OCP ===")
circle = Circle(5)
rectangle = Rectangle(4, 6)
calculator = AreaCalculator()
shapes = [circle, rectangle]
total_area = calculator.calculate_total_area(shapes)
print(f"Total area: {total_area}")

print("\n=== LSP ===")
square = Square(5)
circle_lsp = LiskovCircle(3)
shapes_lsp = [square, circle_lsp]
for shape in shapes_lsp:
    print(f"Area: {shape.calculate_area()}, Perimeter: {shape.calculate_perimeter()}")

print("\n=== ISP ===")
printer = SimplePrinter()
scanner = SimpleScanner()
multifunction = MultiFunctionPrinter()
print(printer.print_document("Test document"))
print(scanner.scan_document())
print(multifunction.copy_document())

print("\n=== DIP ===")
email_sender = EmailSender()
sms_sender = SMSSender()
email_notification = NotificationService(email_sender)
sms_notification = NotificationService(sms_sender)
print(email_notification.send_notification("Hello via Email"))
print(sms_notification.send_notification("Hello via SMS"))

mysql_db = MySQLDatabase()
postgres_db = PostgreSQLDatabase()
mysql_repo = UserRepository(mysql_db)
postgres_repo = UserRepository(postgres_db)
print(mysql_repo.save_user({"name": "John"}))
print(postgres_repo.save_user({"name": "Jane"}))