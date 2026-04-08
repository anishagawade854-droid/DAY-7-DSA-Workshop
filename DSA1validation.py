import sys

class Queue:
    def __init__(self, size):
        self.queueList = []
        self.size = size

    def isFull(self):
        return len(self.queueList) == self.size

    def isEmpty(self):
        return len(self.queueList) == 0

    def enqueue(self, value):
        if self.isFull():
            print("Queue is full")
        else:

            
            self.queueList.append(value)

    def dequeue(self):
        if self.isEmpty():
            return "Queue is empty"
        else:
            return self.queueList.pop(0)

    def display(self):
        print("-----------------")
        print(self.queueList)
        print("-----------------")

    def deleteQueue(self):
        self.queueList = None
        return "Queue deleted"

    def peek(self):
        if self.isEmpty():
            return "Queue is empty"
        else:
            return self.queueList[0]


size = int(input("Enter size of Queue: "))
queueobj = Queue(size)

while True:
    print("\n1. Enqueue")
    print("2. Display")
    print("3. Check isEmpty")
    print("4. Dequeue")
    print("5. Delete Queue")
    print("6. Peek")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        val = int(input("Enter value: "))
        queueobj.enqueue(val)

    elif choice == 2:
        queueobj.display()

    elif choice == 3:
        print(queueobj.isEmpty())

    elif choice == 4:
        print(queueobj.dequeue())

    elif choice == 5:
        print(queueobj.deleteQueue())

    elif choice == 6:
        print(queueobj.peek())

    elif choice == 7:
        sys.exit()