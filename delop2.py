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

    def deletebegin(self):
        if self.head is None:
            print("Empty Linked List")
        else:
            print("Deleted node from beginning:", self.head.data)
            self.head = self.head.next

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

    def deleteend(self):
        if self.head is None:
            print("Empty Linked List")
        elif self.head.next is None:
            print("Deleted node from end:", self.head.data)
            self.head = None
        else:
            current = self.head
            while current.next.next:
                current = current.next
            print("Deleted node from end:", current.next.data)
            current.next = None

    def display(self):
        current = self.head
        if not current:
            print("Linked List is Empty")
            return
        while current:
            print(current.data, end=' ---> ')
            current = current.next
        print("None")

ll = LinkedList()

while True:
    print("\nLinkedList Operations Menu")
    print("1. Insert at Beginning")
    print("2. Display")
    print("3. Delete a Specific Value")
    print("4. Delete from Beginning")
    print("5. Delete from End")
    print("6. Exit")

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
        ll.deletebegin()
    elif choice == '5':
        ll.deleteend()
    elif choice == '6':
        print("Exiting...")
        break
    else:
        print("Enter only ... 1 / 2 / 3 / 4 / 5 / 6")
