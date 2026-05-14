import java.util.*;

public class HashTableTask {
    private static HashSet<Integer> hashSet = new HashSet<>();
    private static Random rand = new Random();

    public static void main(String[] args) {
        generateInitialData();

        Scanner scanner = new Scanner(System.in);
        int choice;

        do {
            System.out.println("\n=== MENU HASH TABLE ===");
            System.out.println("1. INPUT DATA");
            System.out.println("2. HAPUS DATA");
            System.out.println("3. CARI DATA");
            System.out.println("4. TAMPILKAN SEMUA DATA");
            System.out.println("5. KELUAR");
            System.out.print("Pilih menu (1-5): ");
            choice = scanner.nextInt();

            switch (choice) {
                case 1:
                    System.out.print("Masukkan angka: ");
                    int input = scanner.nextInt();
                    if (hashSet.contains(input)) {
                        System.out.println("Data " + input + " sudah ada!");
                    } else {
                        hashSet.add(input);
                        System.out.println("Data " + input + " berhasil ditambahkan.");
                    }
                    break;
                case 2:
                    System.out.print("Masukkan angka yang akan dihapus: ");
                    int hapus = scanner.nextInt();
                    if (hashSet.remove(hapus)) {
                        System.out.println("Data " + hapus + " berhasil dihapus.");
                    } else {
                        System.out.println("Data " + hapus + " tidak ditemukan.");
                    }
                    break;
                case 3:
                    System.out.print("Masukkan angka yang dicari: ");
                    int cari = scanner.nextInt();
                    if (hashSet.contains(cari)) {
                        System.out.println("Data " + cari + " DITEMUKAN!");
                    } else {
                        System.out.println("Data " + cari + " TIDAK DITEMUKAN.");
                    }
                    break;
                case 4:
                    System.out.println("\nData dalam hash table: " + hashSet);
                    System.out.println("Total data: " + hashSet.size() + " angka");
                    break;
                case 5:
                    System.out.println("Terima kasih!");
                    break;
                default:
                    System.out.println("Pilihan tidak valid!");
            }
        } while (choice != 5);

        scanner.close();
    }

    private static void generateInitialData() {
        while (hashSet.size() < 100) {
            hashSet.add(rand.nextInt(1000));
        }
        System.out.println(" 100 angka random unik siap digunakan!");
    }
}