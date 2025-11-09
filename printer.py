from abc import ABC, abstractmethod

class Printer(ABC):
    @abstractmethod
    def print_document(self, document):
        pass

class Scanner(ABC):
    @abstractmethod
    def scan_document(self):
        pass

class Copier(ABC):
    @abstractmethod
    def copy_document(self):
        pass

class SimplePrinter(Printer):
    def print_document(self, document):
        return f"Printing: {document}"

class SimpleScanner(Scanner):
    def scan_document(self):
        return "Scanning document"

class MultiFunctionPrinter(Printer, Scanner, Copier):
    def print_document(self, document):
        return f"Printing: {document}"
    
    def scan_document(self):
        return "Scanning document"
    
    def copy_document(self):
        return "Copying document"