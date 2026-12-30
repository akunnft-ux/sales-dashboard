# 📦 Sales Dashboard

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![Dash](https://img.shields.io/badge/Dash-2.14.2-lightblue?style=for-the-badge&logo=plotly)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker)
![Pandas](https://img.shields.io/badge/Pandas-2.1.4-150458?style=for-the-badge&logo=pandas)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

> **Interactive Sales Dashboard** built with Python Dash + Plotly,
> running inside a Docker container.

---

## 🖼️ Preview

![Dashboard Preview](assets/preview.png)

---

## ✨ Features

- 🏆 **Top 10 Best-Selling Products** — products with the highest sold quantity
- 📉 **10 Slowest-Selling Products** — slow-moving products that need review
- ❌ **Top 10 Most Cancelled Products** — products with the most order cancellations
- 🚚 **Top 10 Most Shipped Products** — products with the most successful shipments
- 📊 **Shipped vs Cancelled Percentage** — order status pie chart
- 💡 **Automatic Insights** — every chart includes business insights
- 📈 **KPI Cards** — Total Orders, Revenue, Shipped Rate, Cancel Rate

---

## 🛠️ Tech Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.11 | Backend |
| Dash | 2.14.2 | Web Framework |
| Plotly | 5.17.0 | Chart Visualization |
| Pandas | 2.1.4 | Data Processing |
| NumPy | 1.26.4 | Numerical Computing |
| Dash Bootstrap | 1.5.0 | UI Components |
| Gunicorn | 21.2.0 | WSGI Server |
| Docker | latest | Containerization |

---

## 📁 Project Structure

```
sales-dashboard/
│
├── app/
│   ├── app.py                 # Main application
│   └── assets/
│       └── style.css          # Custom styling
│
├── data/
│   └── sales.csv              # Sales data (not pushed to GitHub)
│
├── .dockerignore              # Files ignored by Docker
├── .gitignore                 # Files ignored by Git
├── docker-compose.yml         # Docker Compose config
├── Dockerfile                 # Docker build config
├── requirements.txt           # Python dependencies
└── README.md                  # This documentation
```

---

## 🚀 Quick Start

### Prerequisites

Make sure you have installed:
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)

---

### Option 1 — Run via Docker Hub (Fastest)

```bash
# Pull image from Docker Hub
docker pull your-dockerhub-username/sales-dashboard:latest

# Run container
docker run -d \
  -p 8050:8050 \
  --name sales-dashboard \
  your-dockerhub-username/sales-dashboard:latest
```

Open in your browser:
```
http://localhost:8050
```

---

### Option 2 — Build from Source Code

**1. Clone repository**

```bash
git clone https://github.com/your-username/sales-dashboard.git
cd sales-dashboard
```

**2. Prepare the data**

```bash
# Place your CSV file in the data/ folder
cp /path/to/your/sales.csv data/sales.csv
```

> ⚠️ Make sure the CSV has the following columns:
> `Date`, `Status`, `Fulfilment`, `SKU`, `Category`,
> `Size`, `Qty`, `Amount`, `ship-city`, `ship-state`

**3. Build & Run Docker**

```bash
# Build image
docker-compose build --no-cache

# Run container
docker-compose up -d

# Check status
docker ps
```

**4. Access the Dashboard**

```
http://localhost:8050
```

---

## 📊 CSV Data Format

Make sure `sales.csv` has the following column structure:

| Column | Type | Example | Description |
|--------|------|---------|-------------|
| Date | String | 04-30-22 | Order date |
| Status | String | Shipped | Order status |
| Fulfilment | String | Amazon | Fulfillment type |
| SKU | String | JNE3797-KR-L | Product code |
| Category | String | kurta | Product category |
| Size | String | L | Product size |
| Qty | Integer | 1 | Order quantity |
| Amount | Float | 647.62 | Total price |
| ship-city | String | MUMBAI | Shipping city |
| ship-state | String | MAHARASHTRA | Shipping state/province |

---

## 🐳 Docker Commands

```bash
# Build image
docker-compose build

# Run (background)
docker-compose up -d

# Run (with logs)
docker-compose up

# Stop container
docker-compose down

# Restart container
docker-compose restart

# View logs
docker-compose logs -f

# Remove everything (including images)
docker-compose down --rmi all
```

---

## ⚙️ Configuration

Edit `docker-compose.yml` to change the port:

```yaml
ports:
  - "8080:8050"   # Replace 8080 with your desired port
```

Access at:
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
# Check which process uses the port
lsof -i :8050

# Kill process
kill -9 <PID>

# Or change the port in docker-compose.yml
```

### ❌ Error: CSV file not found

```bash
# Make sure the file exists in data/
ls -la data/

# Make sure the filename matches
mv your-file.csv data/sales.csv
```

### ❌ Dashboard empty / no data

Make sure the CSV column names match. Check with:

```python
import pandas as pd
df = pd.read_csv('data/sales.csv')
print(df.columns.tolist())
```

---

## 📈 Dashboard Insights

### 🏆 Top 10 Best-Selling Products
Shows products with the highest total sold quantity.
Use for: **restock priority, ad budget allocation, bundling strategy.**

### 📉 10 Slowest-Selling Products
Shows products with the lowest sales.
Use for: **clearance sale, listing review, discontinuing production.**

### ❌ Top 10 Most Cancelled Products
Shows products with the most cancellations.
Use for: **stock review, listing improvements, price review.**

### 🚚 Top 10 Most Shipped Products
Shows products with the most shipped orders.
Use for: **performance benchmarking, replicating successful strategies.**

### 📊 Shipped vs Cancelled Rate

| Rate | Status | Action |
|------|--------|--------|
| Cancel < 5% | ✅ Very Healthy | Maintain |
| Cancel 5–10% | ⚠️ Needs Monitoring | Investigate |
| Cancel > 10% | 🚨 Critical | Immediate Action |

---

## 🤝 Contributing

Contributions are very welcome! Please:

1. Fork this repository
2. Create a new branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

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

If this project helped you, don't forget to give it a **⭐ Star** on GitHub!

---

<p align="center">
  Built with ❤️ using Python + Dash + Docker
</p>
