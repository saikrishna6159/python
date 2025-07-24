# B.py

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    def insert_at_begin(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def display(self):
        current = self.head
        while current:
            print(current.data, end=' ---> ')
            current = current.next
        print("None")

    def deletevalue(self, key):
        current = self.head
        prev = None

        while current:
            if current.data == key:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                print(f"Value {key} deleted from the list")
                return
            prev = current
            current = current.next

        print(f"Value {key} not found in the list")

ll = LinkedList()

while True:
    print("\nLinkedList Operations Menu")
    print("1. Insert at Beginning")
    print("2. Display")
    print("3. Delete a value")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        data = int(input("Enter a value to insert: "))
        ll.insert_at_begin(data)
    elif choice == '2':
        print("Linked List:")
        ll.display()
    elif choice == '3':
        key = int(input("Enter the value you want to delete: "))
        ll.deletevalue(key)
    elif choice == '4':
        print("Exit the operation...")
        break
    else:
        print("Enter only ... 1 / 2 / 3 / 4")
