# Homework 9: define classes for adress book, which stores some contacts (name and associated phone numbers):
# Field - parent class for all fields (name and phone).
#
# Name - class for contact name (without additional logic); inherits Field class.
#
# Phone - class for contact's phone number (adds number validation - should have 10 digits); 
# inherits Field class.
#
# Record - class for contact itself; store name and list of phone numbers. Can add, find, 
# edit(replace), and remove phone number.
#
# AddressBook - class for the whole adress book; inherits UserDict class. 
# As a dictionary, stores Records as values with Record.name as a key. Can add, find and delete Record by its name.

from collections import UserDict

# Define class Field to store some values (name or phone)
class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

# Define class Name to store Record name
class Name(Field):
    def __init__(self, value):
         # Assigning value via setter allows always check value
         self.name = value

    # Define getter
    @property
    def name(self):
         return self.value

    # Also define setter
    @name.setter
    def name(self, value):
         # Strip unnecessary characters and explicitly convert to string
         value = str(value).strip()
         # Check if name is empty
         if not value:
              # Raise error if name is empty
              raise ValueError("Name cannot be empty.")
         self.value = value  

# Define class Phone to store phone number. Phone inherits Field class
# Add a validation for Phone creation
class Phone(Field):
    # We get some phone value (probably string), that we should assign to Phone
    def __init__(self, value):
          # Assigning value via setter allows always check value
          self.phone = value

    # Define getter
    @property
    def phone(self):
      return self.value
          
    # Also define setter
    @phone.setter
    def phone(self, value):
      # Explicitly convert to string and strip unnecessary chars
      value = str(value).strip()
      # Check that it is valid phone (10 digits). If not, raise a ValueError
      if not(len(value) == 10 and value.isdigit()):
            raise ValueError(f'{value} is not a valid phone number (must be 10 digits)')
      self.value = value
          
# Define Record class, to store record in adress book (name and associated phone numbers)
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    # Define method to add phone number
    def add_phone(self, phone):
          # Create Phone object and append it to phones list
          self.phones.append(Phone(phone))

    # Define method to find phone number in Record
    def find_phone(self, phone):
          # Convert to string explicitly and strip unnecessary chars
          phone = str(phone).strip()
          # Loop through phones to find required values, and return apropriate Phone object (or None)
          for p in self.phones:
                if p.value == phone:
                      return p
          return None
          
    # Define method to edit (replace) existing phone number in Record
    def edit_phone(self, old_phone, new_phone):
          # Find required phone number using find_phone method
          p = self.find_phone(old_phone)
          # If number does not exist, just return False
          if p is None:
                return False
          # If number exists, assign new value to corresponding Phone object and return True
          p.value = Phone(new_phone).value
          return True
    
    # Define method to remove phone number from Record
    def remove_phone(self, phone):
          # Find required phone number using find_phone method
          p = self.find_phone(phone)
          # If number does not exist, just return False
          if p is None:
                return False
          # If number exists, remove it from phones list and return True
          self.phones.remove(p)
          return True

    # Define string representation if the Record object
    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

# Define class for the while adress book (inherited from UserDict).
# It stores Records as dict items, Name is a key, and record is a value
class AddressBook(UserDict):
    # Define method to add new record to adress book (add type hint for record)
    def add_record(self, record: Record):
            # Assign provided record as a value for Record's name as a key
            self.data[record.name.value] = record
    
    # Define method to find required Record by its name
    def find(self, name):
         # Convert to string explicitly and strip unnecessary chars
         name = str(name).strip()
         # Return apropriate dict item
         return self.data.get(name)
    
    # Define method to delete Record by its name
    def delete(self, name):
         # Convert to string explicitly and strip unnecessary chars
         name = str(name).strip()
         # Return True if succesfully deleted (self.data.pop found required item and returned its value)
         # Return False if not found (because pop provide None in that case, and is not None return False)
         return self.data.pop(name, None) is not None

# Homework 9: define classes for adress book, which stores some contacts (name and associated phone numbers):
# Field - parent class for all fields (name and phone).
#
# Name - class for contact name (without additional logic); inherits Field class.
#
# Phone - class for contact's phone number (adds number validation - should have 10 digits); 
# inherits Field class.
#
# Record - class for contact itself; store name and list of phone numbers. Can add, find, 
# edit(replace), and remove phone number.
#
# AddressBook - class for the whole adress book; inherits UserDict class. 
# As a dictionary, stores Records as values with Record.name as a key. Can add, find and delete Record by its name.

from collections import UserDict

# Define class Field to store some values (name or phone)
class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

# Define class Name to store Record name (without additional logic)
class Name(Field):
    pass

# Define class Phone to store phone number. Phone inherits Field class
# Add a validation for Phone creation
class Phone(Field):
    # We get some phone value (probably string), that we should assign to Phone
    def __init__(self, value):
          # Explicitly convert to string and strip unnecessary chars
          value = str(value).strip()
          # Check that it is valid phone (10 digits). If not, raise a ValueError
          if not(len(value) == 10 and value.isdigit()):
                raise ValueError(f'{value} is not a valid phone number (must be 10 digits)')
          # Because Phone inherit Field, call Field constructor
          super().__init__(value)
          
# Define Record class, to store record in adress book (name and associated phone numbers)
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    # Define method to add phone number
    def add_phone(self, phone):
          # Create Phone object and append it to phones list
          self.phones.append(Phone(phone))

    # Define method to find phone number in Record
    def find_phone(self, phone):
          # Convert to string explicitly and strip unnecessary chars
          phone = str(phone).strip()
          # Loop through phones to find required values, and return apropriate Phone object (or None)
          for p in self.phones:
                if p.value == phone:
                      return p
          return None
          
    # Define method to edit (replace) existing phone number in Record
    def edit_phone(self, old_phone, new_phone):
          # Find required phone number using find_phone method
          p = self.find_phone(old_phone)
          # If number does not exist, just return False
          if p is None:
                return False
          # If number exists, assign new value to corresponding Phone object and return True
          p.value = Phone(new_phone).value
          return True
    
    # Define method to remove phone number from Record
    def remove_phone(self, phone):
          # Find required phone number using find_phone method
          p = self.find_phone(phone)
          # If number does not exist, just return False
          if p is None:
                return False
          # If number exists, remove it from phones list and return True
          self.phones.remove(p)
          return True

    # Define string representation if the Record object
    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

# Define class for the while adress book (inherited from UserDict).
# It stores Records as dict items, Name is a key, and record is a value
class AddressBook(UserDict):
    # Define method to add new record to adress book (add type hint for record)
    def add_record(self, record: Record):
            # Assign provided record as a value for Record's name as a key
            self.data[record.name.value] = record
    
    # Define method to find required Record by its name
    def find(self, name):
         # Convert to string explicitly and strip unnecessary chars
         name = str(name).strip()
         # Return apropriate dict item
         return self.data.get(name)
    
    # Define method to delete Record by its name
    def delete(self, name):
         # Convert to string explicitly and strip unnecessary chars
         name = str(name).strip()
         # Return True if succesfully deleted (self.data.pop found required item and returned its value)
         # Return False if not found (because pop provide None in that case, and is not None return False)
         return self.data.pop(name, None) is not None
