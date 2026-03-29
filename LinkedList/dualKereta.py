class Gerbong:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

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
        self.head.prev = gerbong_baru  # Perbaikan: menautkan gerbong sebelumnya ke gerbong baru
        self.head = gerbong_baru
        
    def Tambah_diakhir(self, data):
        gerbong_baru = Gerbong(data)
        if not self.head:
            self.head = gerbong_baru
            self.tail = gerbong_baru
            return
        
        self.tail.next = gerbong_baru
        gerbong_baru.prev = self.tail  # Perbaikan: pointer prev dari gerbong baru menunjuk ke tail saat ini
        self.tail = gerbong_baru
        
    def hapus_gerbong(self, data):
        if not self.head:
            print("gerbong kosong")
            return
        
        if self.head.data == data:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            else:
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
        
        target = current.next
        current.next = target.next
        target.next.prev = current
        
    def display(self, reverse=False):
        if not reverse:
            current = self.head
            print("Maju: ", end="")
            while current:
                print(current.data, end=" -> ")
                current = current.next
        else:
            current = self.tail
            print("Mundur: ", end="")
            while current:
                print(current.data, end=" -> ")
                current = current.prev
        print("None")

if __name__ == '__main__':
    kereta_ku = Kereta()
    
    print("Menambah 10 di akhir:")
    kereta_ku.Tambah_diakhir(10)
    kereta_ku.display()
    
    print("\nMenambah 20 di akhir:")
    kereta_ku.Tambah_diakhir(20)
    kereta_ku.display()
    kereta_ku.display(reverse=True)
    
    print("\nMenambah 5 di awal:")
    kereta_ku.Tambah_diawal(5)
    kereta_ku.display()
    kereta_ku.display(reverse=True)
