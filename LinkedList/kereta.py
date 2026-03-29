class Gerbong:
    def __init__(self, data):
        self.data = data
        self.next = None
        
class Kereta:
    def __init__(self):
        self.head = None
        self.tail = None
        
    def Tambah_diawal(self, data):
        gerbong_baru = Gerbong(data)
        if not self.head:
            self.head = gerbong_baru
            self.tail = gerbong_baru
            return
        
        gerbong_baru.next = self.head
        self.head = gerbong_baru
        
    def Tambah_diakhir(self, data):
        gerbong_baru = Gerbong(data)
        if not self.head:
            self.head = gerbong_baru
            self.tail = gerbong_baru
            return
            
        self.tail.next = gerbong_baru
        self.tail = gerbong_baru
        
    def Copot_gerbong(self, data):
        if not self.head:
            print("gerbong kosong")
            return

        if self.head.data == data:
            self.head = self.head.next
            if not self.head:
                self.tail = None
            return
        
        current = self.head
        while current.next and current.next.data != data:
            current = current.next
            
        if not current.next:
            print(f"data {data} tidak ditemukan")
            return

        if current.next == self.tail:
            self.tail = current
            self.tail.next = None
            return
        
        current.next = current.next.next
        
    def reverse(self):
        current = self.head
        prev = None
        tail_baru = self.head
        
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
            
        self.tail = tail_baru
        self.head = prev

        
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
        
kereta_ku = Kereta()
kereta_ku.Tambah_diakhir(10)
kereta_ku.Tambah_diawal(5)
kereta_ku.Tambah_diakhir(15)
kereta_ku.Copot_gerbong(10)
kereta_ku.Tambah_diawal(2)
kereta_ku.Copot_gerbong(15)
kereta_ku.Tambah_diakhir(20)

kereta_ku.display()
kereta_ku.reverse()
kereta_ku.display()
