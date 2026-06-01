# Tugas Mandiri 5 - Object Filling

## Implementasi Scan Line Polygon Fill

| Informasi | Keterangan |
| --- | --- |
| Mata Kuliah | Grafika Komputer |
| Materi | Object Filling |
| Algoritma | Scan Line Polygon Fill |
| Bahasa Pemrograman | Python |
| Library Visualisasi | Matplotlib |

## 1. Pendahuluan

**Scan Line Polygon Fill** adalah algoritma untuk mengisi area bagian dalam
sebuah poligon. Algoritma ini bekerja dengan memindai poligon menggunakan
garis horizontal (*scan line*) dari bawah ke atas.

Pada setiap nilai koordinat `y`, program mencari titik potong antara *scan
line* dan setiap sisi (*edge*) poligon. Titik-titik potong tersebut diurutkan
dari kiri ke kanan, kemudian piksel di antara setiap pasangan titik potong
diisi dengan warna.

## 2. Tujuan Implementasi

Implementasi ini bertujuan untuk:

1. Menghitung titik potong setiap *scan line* dengan sisi poligon.
2. Menangani kasus khusus ketika *scan line* melewati vertex.
3. Mengisi piksel yang berada di dalam area poligon.
4. Menampilkan hasil pengisian secara visual menggunakan Matplotlib.

## 3. Dasar Perhitungan

Titik potong pada sumbu `x` dihitung menggunakan interpolasi linear:

$$
x = x_1 + \frac{(y-y_1)(x_2-x_1)}{y_2-y_1}
$$

Keterangan:

| Simbol | Penjelasan |
| --- | --- |
| $x$ | Koordinat titik potong pada sumbu horizontal |
| $y$ | Posisi *scan line* yang sedang diproses |
| $(x_1, y_1)$ | Vertex awal sebuah *edge* |
| $(x_2, y_2)$ | Vertex akhir sebuah *edge* |

## 4. Penanganan Kasus Khusus

Ketika sebuah *scan line* tepat melewati vertex, titik potong berpotensi
dihitung dua kali karena satu vertex dapat dimiliki oleh dua *edge*.

Untuk mencegah perhitungan ganda, implementasi ini menggunakan interval
setengah terbuka:

```text
y_min <= y < y_max
```

Dengan aturan tersebut, vertex pada ujung bawah sebuah *edge* tetap dihitung,
sedangkan vertex pada ujung atas tidak dihitung kembali. *Edge* horizontal
juga dilewati karena tidak menghasilkan titik potong yang diperlukan untuk
proses pengisian.

## 5. Alur Algoritma

Proses pengisian poligon dilakukan dengan langkah-langkah berikut:

1. Tentukan nilai minimum dan maksimum koordinat `y` dari seluruh vertex.
2. Iterasikan *scan line* dari `y_min` hingga `y_max`.
3. Periksa setiap *edge* poligon.
4. Abaikan *edge* horizontal.
5. Hitung koordinat `x` jika *scan line* memotong sebuah *edge*.
6. Urutkan seluruh titik potong berdasarkan nilai `x`.
7. Pasangkan titik potong dari kiri ke kanan.
8. Isi piksel pada rentang setiap pasangan titik potong.
9. Tampilkan hasil pengisian dan garis batas poligon.

## 6. Struktur Program

Kode sumber tersedia pada file [`scanline_polygon_fill.py`](./scanline_polygon_fill.py).

Program dibagi menjadi beberapa komponen utama:

| Komponen | Fungsi |
| --- | --- |
| `DEFAULT_POLYGON` | Menyimpan koordinat vertex poligon contoh |
| `scanline_polygon_fill()` | Menghitung daftar piksel di dalam poligon |
| `create_visualization()` | Membuat visualisasi area isi dan batas poligon |
| `parse_args()` | Membaca argumen dari command line |
| `main()` | Menjalankan algoritma dan menampilkan atau menyimpan hasil |

Koordinat vertex poligon yang digunakan:

```python
DEFAULT_POLYGON = (
    (10, 0),
    (10, 30),
    (20, 40),
    (30, 30),
    (40, 40),
    (52, 28),
    (52, 20),
    (80, 25),
    (80, 0),
)
```

## 7. Cara Menjalankan Program

Pastikan Python dan Matplotlib telah terpasang. Jalankan program dari
terminal:

```bash
python scanline_polygon_fill.py
```

Untuk menyimpan visualisasi sebagai file PNG tanpa membuka jendela plot:

```bash
python scanline_polygon_fill.py --output hasil_scanline.png --no-show
```

## 8. Menjalankan Animasi

Program juga dapat menampilkan proses pengisian poligon secara bertahap. Pada
animasi, garis putus-putus hijau menunjukkan *scan line* yang sedang aktif dan
titik merah menunjukkan posisi perpotongan dengan sisi poligon.

Untuk menampilkan animasi secara interaktif:

```bash
python scanline_polygon_fill.py --animate
```

Untuk menyimpan animasi sebagai file GIF:

```bash
python scanline_polygon_fill.py --animation-output animasi_scanline.gif --no-show
```

Kecepatan animasi dapat diatur menggunakan opsi `--interval`. Nilainya
ditentukan dalam milidetik:

```bash
python scanline_polygon_fill.py --animate --interval 120
```

## 9. Hasil Implementasi

Program menghasilkan **2176 piksel** terisi untuk poligon contoh. Hasil
visualisasi tersedia pada file [`hasil_scanline.png`](./hasil_scanline.png).

![Hasil visualisasi Scan Line Polygon Fill](./hasil_scanline.png)

Warna kuning menunjukkan piksel yang berada di dalam poligon, sedangkan garis
biru menunjukkan batas poligon.

Animasi proses pengisian tersedia pada file
[`animasi_scanline.gif`](./animasi_scanline.gif).

![Animasi Scan Line Polygon Fill](./animasi_scanline.gif)

## 10. Kesimpulan

Algoritma Scan Line Polygon Fill berhasil diterapkan untuk mengisi area dalam
poligon dengan memanfaatkan pencarian titik potong pada setiap garis
horizontal. Penggunaan interval setengah terbuka memastikan vertex ditangani
secara konsisten dan mencegah perhitungan titik potong ganda.

Implementasi dipisahkan menjadi fungsi perhitungan dan fungsi visualisasi agar
kode lebih mudah dibaca, diuji, dan dikembangkan lebih lanjut.
# scanline-polygon-fill-visualizer
