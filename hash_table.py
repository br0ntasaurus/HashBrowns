class Contact:
    def __init__(self, name, phone_number):
        self.name = name
        self.number = phone_number
    def __str__(self):
        return f'Name: {self.name}, Phone Number: {self.phone_number}'
    if __name__ == "__main__":
        contact = contact("Alice", "123-456-7890")
        print(contact)

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

class HashTable:

    def __init__(self, size=20):
        self.size = size
        self.data = [None] * self.size

    def hash_function(self, key):
        hash_sum = sum(ord(char) for char in key)
        return hash_sum % self.size

    def insert(self, key, value):
        index = self.hash_function(key)
        new_contact = Contact(key, value)
        new_node = Node(new_contact)

        if self.data[index] is None:
            self.data[index] = new_node
        else:
            current_node = self.data[index]
            
            while current_node:
                if current_node.data.name == key:
                    current_node.data.phone_number = value
                    return
                if current_node.next is None:
                    break
                current_node = current_node.next
            
            current_node.next = new_node

    def search(self, key):
        index = self.hash_function(key)
        current_node = self.data[index]
        
        while current_node:
            if current_node.data.name == key:
                return current_node.data
            current_node = current_node.next
        
        return None

    def print_table(self):
        print("Hash Table Contents:")
        for i in range(self.size):
            print(f"Index {i}: ", end="")
            current_node = self.data[i]
            
            if current_node is None:
                print("None")
            else:
                while current_node:
                    print(f"-> {current_node.data}", end=" ")
                    current_node = current_node.next
                print()

if __name__ == "__main__":
    contacts_table = HashTable()

    print("Inserting contacts:")
    contacts_table.insert("Alice", "123-456-7890")
    contacts_table.insert("Bob", "987-654-3210")
    contacts_table.insert("Charlie", "555-111-2222")
    contacts_table.insert("Dave", "333-444-5555") 
    contacts_table.print_table()

    print("\nUpdating Bob's phone number:")
    contacts_table.insert("Bob", "999-888-7777")
    contacts_table.print_table()
    
    print("\nSearching for Alice:")
    contact = contacts_table.search("Alice")
    if contact:
        print(f"Found: {contact}")
    else:
        print("Alice not found.")

    print("\nSearching for Eve:")
    contact = contacts_table.search("Eve")
    if contact:
        print(f"Found: {contact}")
    else:
        print("Eve not found.")

# Test your hash table implementation here.  
table = HashTable(10)
table.insert("John", "909-876-1234")
table.insert("Rebecca", "111-555-0002")
table.insert("Amy", "111-222-3333") 
table.insert("May", "222-333-1111")
contact = table.search("John") 
print("\nSearch result:", contact)
table.print_table()
