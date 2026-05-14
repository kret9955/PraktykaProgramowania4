class Node:

    def __init__(self, elem, next_element = None):
        self.element = elem
        self.next = next_element

class List:
    def __init__(self):
        self.head = None

    def add_element(self, element):
        new = Node(element)
        if self.head is None:
            self.head = new
        else:
            tmp = self.head
            while tmp.next is not None:
                tmp = tmp.next

            tmp.next = new

class Iterator:

    def __init__(self):
        self.i = 0 #licznik elementów
        self.element = None


    def iterate(self, head):
        self.i = 0
        self.element = head
        while self.element is not None:
            print(self.element.element)
            self.i += 1
            self.element = self.element.next
        print("Liczba elementow: ", self.i)

if __name__ == "__main__":
    list = List()
    iter = Iterator()
    list.add_element(1)
    list.add_element(2)
    list.add_element(3)
    list.add_element(4)
    iter.iterate(list.head)