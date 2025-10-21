#definir the node class
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

#definir the LinkedList
class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def print_list (self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next

    def append (self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length+= 1 

    def reverse (self):
        if not self.head or not self.head.next :
            return
        prev = None
        temp = self.head
        self.tail = self.head

        while temp:
            next_node = temp.next
            temp.next = prev
            prev = temp
            temp = next_node
        self.head = prev    

my_linked_list = LinkedList(1)  
my_linked_list.append(2)
my_linked_list.append(3)
my_linked_list.append(4)
my_linked_list.append(5)

print("Original linked List:")

my_linked_list.print_list()

my_linked_list.reverse()

print("Reverse Linked List:")

my_linked_list.print_list()

