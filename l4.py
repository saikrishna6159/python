class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        newnode = Node(data)
        if self.head is None:
            self.head = newnode
            print(f"{data} inserted at end (first node).")
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = newnode
        print(f"{data} inserted at end.")

    def search(self, key):
        pos = 1
        current = self.head
        while current:
            if current.data == key:
                print(f"{key} found in the linked list at position {pos}.")
                return True
            current = current.next
            pos += 1
        print(f"{key} not found in the linked list.")
        return False

    def display(self):
        current = self.head
        if not current:
            print("Linked List is empty.")
            return
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

# Test code with menu
ll = LinkedList()

while True:
    print("\nLinked List Menu")
    print("1. Insert at End")
    print("2. Search")
    print("3. Display")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        try:
            data = int(input("Enter data to insert: "))
            ll.insert_at_end(data)
        except ValueError:
            print("Please enter a valid integer.")
    elif choice == '2':
        try:
            key = int(input("Enter value to search: "))
            ll.search(key)
        except ValueError:
            print("Please enter a valid integer.")
    elif choice == '3':
        ll.display()
    elif choice == '4':
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Please choose 1, 2, 3, or 4.")
