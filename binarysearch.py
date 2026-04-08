
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None  # tail rakhenge taaki end mein O(1) mein add ho

    # 1 & 4. Add Node at End
    def add_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        print(f"{data} added at end")

    # 2. Add Node at Beginning  
    def add_at_beginning(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        print(f"{data} added at beginning")

    # 3. Add Node in Between after a given value
    def add_in_between(self, data, after_val):
        if self.head is None:
            print("List is empty, adding at beginning")
            self.add_at_beginning(data)
            return
        
        current = self.head
        while current and current.data != after_val:
            current = current.next
        
        if current is None:
            print(f"{after_val} not found in list")
        else:
            new_node = Node(data)
            new_node.next = current.next
            current.next = new_node
            if current == self.tail:  # agar tail ke baad add kiya
                self.tail = new_node
            print(f"{data} added after {after_val}")

    # 5. Display Linked List
    def display(self):
        if self.head is None:
            print("Linked List is empty")
            return
        current = self.head
        while current:
            print(current.data, end=" -> " if current.next else "")
            current = current.next
        print()

# Menu Driven Program
if __name__ == '__main__':
    obj = LinkedList()  # LinkedList object created
    
    while True:
        print("\n1. Add Node LinkedList   :")
        print("2. Add Node in Beginning :")
        print("3. Add Node in Between   :") 
        print("4. Add Node in End       :")
        print("5. Display Linked List   :")
        print("6. Exit                  :")
        
        ch = int(input('Enter your choice: '))
        
        if ch == 1 or ch == 4:
            data = int(input("Enter data: "))
            obj.add_at_end(data)
        elif ch == 2:
            data = int(input("Enter data: "))
            obj.add_at_beginning(data)
        elif ch == 3:
            data = int(input("Enter data to insert: "))
            after = int(input("Enter value after which to insert: "))
            obj.add_in_between(data, after)
        elif ch == 5:
            obj.display()
        elif ch == 6:
            print("Exiting...")
            break
        else:
            print("Invalid choice")


