class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        
    def push(self, data):
        newNode = Node(data)
        if not self.head:
            self.head = newNode
            self.tail = newNode
            return
            
        self.tail.next = newNode
        self.tail = newNode
        
    def pop(self):
        if not self.head:
            print("tidak ada yg di pop")
            return
        
        pop = self.head.data
        self.head = self.head.next
        
        if not self.head:
            self.tail = None
        
        return pop
    
    def peek(self):
        if not self.head:
            print("antrian kosong, tidak ada yang bisa diintip")
            return None
        return self.head.data
    
    def display(self):
        if not self.head:
            print("Tumpukan Kosong")
            return
        
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
    
if __name__ == '__main__':
    antrean_bank = Queue()
    
    antrean_bank.push("Nasabah 1")
    antrean_bank.push("Nasabah 2")
    antrean_bank.push("Nasabah 3")
    antrean_bank.display()
    
    print(f"Melayani: {antrean_bank.pop()}")
    antrean_bank.display()