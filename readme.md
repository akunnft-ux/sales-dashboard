# 📦 Sales Dashboard

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![Dash](https://img.shields.io/badge/Dash-2.14.2-lightblue?style=for-the-badge&logo=plotly)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker)
![Pandas](https://img.shields.io/badge/Pandas-2.1.4-150458?style=for-the-badge&logo=pandas)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

> **Interactive Sales Dashboard** berbasis Python Dash + Plotly, 
> berjalan di dalam Docker Container.

---

## 🖼️ Preview

![Dashboard Preview](assets/preview.png)

---

## ✨ Fitur

- 🏆 **Top 10 Produk Terlaris** — Produk dengan qty terjual terbanyak
- 📉 **10 Produk Paling Tidak Laku** — Produk slow-moving yang perlu evaluasi
- ❌ **Top 10 Produk Cancelled** — Produk dengan pembatalan order terbanyak
- 🚚 **Top 10 Produk Shipped** — Produk yang paling sering berhasil dikirim
- 📊 **Persentase Shipped vs Cancelled** — Pie chart status order
- 💡 **Insight Otomatis** — Setiap chart dilengkapi insight bisnis
- 📈 **KPI Cards** — Total Order, Revenue, Shipped Rate, Cancel Rate

---

## 🛠️ Tech Stack

| Technology | Version | Kegunaan |
|------------|---------|----------|
| Python | 3.11 | Backend |
| Dash | 2.14.2 | Web Framework |
| Plotly | 5.17.0 | Visualisasi Chart |
| Pandas | 2.1.4 | Data Processing |
| NumPy | 1.26.4 | Komputasi Numerik |
| Dash Bootstrap | 1.5.0 | UI Components |
| Gunicorn | 21.2.0 | WSGI Server |
| Docker | latest | Containerization |

---

## 📁 Struktur Project

```
sales-dashboard/
│
├── app/
│   ├── app.py                 # Main application
│   └── assets/
│       └── style.css          # Custom styling
│
├── data/
│   └── sales.csv              # Data penjualan (tidak di-push ke GitHub)
│
├── .dockerignore              # File yang diabaikan Docker
├── .gitignore                 # File yang diabaikan Git
├── docker-compose.yml         # Docker Compose config
├── Dockerfile                 # Docker build config
├── requirements.txt           # Python dependencies
└── README.md                  # Dokumentasi ini
```

---

## 🚀 Quick Start

### Prerequisites

Pastikan sudah install:
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)

---

### Option 1 — Jalankan via Docker Hub (Tercepat)

```bash
# Pull image dari Docker Hub
docker pull your-dockerhub-username/sales-dashboard:latest

# Jalankan container
docker run -d \
  -p 8050:8050 \
  --name sales-dashboard \
  your-dockerhub-username/sales-dashboard:latest
```

Buka browser:
```
http://localhost:8050
```

---

### Option 2 — Build dari Source Code

**1. Clone repository**

```bash
git clone https://github.com/your-username/sales-dashboard.git
cd sales-dashboard
```

**2. Siapkan data**

```bash
# Letakkan file CSV kamu di folder data/
cp /path/to/your/sales.csv data/sales.csv
```

> ⚠️ Pastikan file CSV memiliki kolom berikut:
> `Date`, `Status`, `Fulfilment`, `SKU`, `Category`, 
> `Size`, `Qty`, `Amount`, `ship-city`, `ship-state`

**3. Build & Run Docker**

```bash
# Build image
docker-compose build --no-cache

# Jalankan container
docker-compose up -d

# Cek status
docker ps
```

**4. Akses Dashboard**

```
http://localhost:8050
```

---

## 📊 Format Data CSV

Pastikan file `sales.csv` memiliki struktur kolom seperti berikut:

| Kolom | Tipe | Contoh | Keterangan |
|-------|------|--------|------------|
| Date | String | 04-30-22 | Tanggal order |
| Status | String | Shipped | Status order |
| Fulfilment | String | Amazon | Jenis fulfillment |
| SKU | String | JNE3797-KR-L | Kode produk |
| Category | String | kurta | Kategori produk |
| Size | String | L | Ukuran produk |
| Qty | Integer | 1 | Jumlah order |
| Amount | Float | 647.62 | Total harga |
| ship-city | String | MUMBAI | Kota pengiriman |
| ship-state | String | MAHARASHTRA | Provinsi pengiriman |

---

## 🐳 Docker Commands

```bash
# Build image
docker-compose build

# Jalankan (background)
docker-compose up -d

# Jalankan (dengan log)
docker-compose up

# Stop container
docker-compose down

# Restart container
docker-compose restart

# Lihat log
docker-compose logs -f

# Hapus semua (termasuk image)
docker-compose down --rmi all
```

---

## ⚙️ Konfigurasi

Edit `docker-compose.yml` untuk mengubah port:

```yaml
ports:
  - "8080:8050"   # Ganti 8080 dengan port yang kamu inginkan
```

Akses di:
```
http://localhost:8080
```

---

## 🔧 Troubleshooting

### ❌ Error: numpy binary incompatibility

```bash
docker-compose down --rmi all
docker builder prune -f
docker-compose build --no-cache
docker-compose up -d
```

### ❌ Error: Port already in use

```bash
# Cek port yang dipakai
lsof -i :8050

# Kill process
kill -9 <PID>

# Atau ganti port di docker-compose.yml
```

### ❌ Error: File CSV tidak ditemukan

```bash
# Pastikan file ada di folder data/
ls -la data/

# Pastikan nama file sesuai
mv your-file.csv data/sales.csv
```

### ❌ Dashboard kosong / tidak ada data

Pastikan nama kolom CSV sesuai. Cek dengan:

```python
import pandas as pd
df = pd.read_csv('data/sales.csv')
print(df.columns.tolist())
```

---

## 📈 Insight Dashboard

### 🏆 Top 10 Produk Terlaris
Menampilkan produk dengan total qty terjual tertinggi.
Gunakan untuk: **prioritas restock, alokasi budget iklan, strategi bundling.**

### 📉 10 Produk Tidak Laku
Menampilkan produk dengan penjualan terendah.
Gunakan untuk: **clearance sale, evaluasi listing, stop produksi.**

### ❌ Top 10 Produk Cancelled
Menampilkan produk dengan pembatalan terbanyak.
Gunakan untuk: **evaluasi stok, perbaikan listing, review harga.**

### 🚚 Top 10 Produk Shipped
Menampilkan produk dengan order shipped terbanyak.
Gunakan untuk: **benchmark performa, replikasi strategi.**

### 📊 Shipped vs Cancelled Rate

| Rate | Status | Aksi |
|------|--------|------|
| Cancel < 5% | ✅ Sangat Sehat | Pertahankan |
| Cancel 5–10% | ⚠️ Perlu Monitor | Investigasi |
| Cancel > 10% | 🚨 Berbahaya | Tindakan Segera |

---

## 🤝 Contributing

Kontribusi sangat welcome! Silakan:

1. Fork repository ini
2. Buat branch baru (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan (`git commit -m 'Add AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

---

## 📄 License

Distributed under the MIT License. 
See `LICENSE` for more information.

---

## 👤 Author

**Your Name**
- GitHub: [@your-username](https://github.com/your-username)
- Docker Hub: [your-dockerhub-username](https://hub.docker.com/u/your-dockerhub-username)
- LinkedIn: [Your Name](https://linkedin.com/in/your-profile)

---

## ⭐ Support

Kalau project ini membantu, jangan lupa kasih **⭐ Star** di GitHub ya!

---

<p align="center">
  Built with ❤️ using Python + Dash + Docker
</p>
