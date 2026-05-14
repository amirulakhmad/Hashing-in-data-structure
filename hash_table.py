import random

class HashTable:
    def __init__(self, size=200):
        self.size = size
        self.table = [None] * size
        self.deleted = object()

    def _hash(self, key):
        return key % self.size

    def insert(self, key):
        index = self._hash(key)
        while self.table[index] not in (None, self.deleted):
            if self.table[index] == key:
                return False
            index = (index + 1) % self.size
        self.table[index] = key
        return True

    def delete(self, key):
        index = self._hash(key)
        while self.table[index] is not None:
            if self.table[index] == key:
                self.table[index] = self.deleted
                return True
            index = (index + 1) % self.size
        return False

    def search(self, key):
        index = self._hash(key)
        while self.table[index] is not None:
            if self.table[index] == key:
                return True
            index = (index + 1) % self.size
        return False

    def display(self):
        data = [x for x in self.table if x not in (None, self.deleted)]
        print(f"Data: {data}")
        print(f"Total data: {len(data)} angka")

def main():
    ht = HashTable()
    
    # Generate 100 random unique numbers
    count = 0
    while count < 100:
        num = random.randint(0, 999)
        if ht.insert(num):
            count += 1
    
    print("✓ 100 angka random unik siap digunakan!")
    
    while True:
        print("\n=== MENU HASH TABLE ===")
        print("1. INPUT DATA")
        print("2. HAPUS DATA")
        print("3. CARI DATA")
        print("4. TAMPILKAN DATA")
        print("5. KELUAR")
        
        choice = input("Pilih menu (1-5): ")
        
        if choice == '1':
            try:
                val = int(input("Masukkan angka: "))
                if ht.insert(val):
                    print(f"✓ Data {val} berhasil ditambahkan!")
                else:
                    print(f"✗ Data {val} sudah ada!")
            except ValueError:
                print("✗ Masukkan angka yang valid!")
                
        elif choice == '2':
            try:
                val = int(input("Masukkan angka yang akan dihapus: "))
                if ht.delete(val):
                    print(f"✓ Data {val} berhasil dihapus!")
                else:
                    print(f"✗ Data {val} tidak ditemukan!")
            except ValueError:
                print("✗ Masukkan angka yang valid!")
                
        elif choice == '3':
            try:
                val = int(input("Masukkan angka yang dicari: "))
                if ht.search(val):
                    print(f"✓ Data {val} DITEMUKAN!")
                else:
                    print(f"✗ Data {val} TIDAK DITEMUKAN!")
            except ValueError:
                print("✗ Masukkan angka yang valid!")
                
        elif choice == '4':
            ht.display()
            
        elif choice == '5':
            print("Terima kasih!")
            break
            
        else:
            print("✗ Pilihan tidak valid!")

if __name__ == "__main__":
    main()