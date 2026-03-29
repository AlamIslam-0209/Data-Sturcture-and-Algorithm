class Blok:
    def __init__(self, data):
        self.data = data
        self.next = None
        
class Stack:
    def __init__(self):
        self.top = None
        
    def push(self, data):
        newBlok = Blok(data)
        
        newBlok.next = self.top
        self.top = newBlok
        
        print("Berhasil menumpuk", data)
        
    def pop(self):
        if not self.top:
            print("Tumpukan Kosong, tidak ada yang bisa dikeluarkan")
            return None
        
        pop = self.top.data
        self.top = self.top.next
        print("Berhasil mengeluarkan ", pop)
        return pop
    
    def peek(self):
        if not self.top:
            print("Tumpukan kosong, tidak ada yang bisa diintip")
            return None
        return self.top.data
    
    def display(self):
        if not self.top:
            print("Tumpukan Kosong")
            return
        
        current = self.top
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
        
if __name__ == '__main__':
    tumpukan_buku = Stack()
    
    # Taruh buku satu per satu
    tumpukan_buku.push("Buku Kalkulus")
    tumpukan_buku.push("Buku Aljabar Linear")
    tumpukan_buku.push("Buku Struktur Data")
    
    tumpukan_buku.display()
    
    # Ngintip buku paling atas
    print(f"Buku paling atas sekarang: {tumpukan_buku.peek()}\n")
    
    # Ambil buku paling atas
    tumpukan_buku.pop()
    tumpukan_buku.display()