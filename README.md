# Bike Sharing Data Analysis Dashboard

Proyek ini menganalisis dataset `Bike Sharing` untuk menggali `insight` terkait pola penyewaan sepeda (Casual vs Registered) berdasarkan musim, cuaca, dan kategori waktu.

## Pertanyaan

1. Apakah fluktuasi penyewaan sepeda antar musim disebabkan oleh perubahan perilaku pengguna _casual_ atau pengguna _registered_?
2. Bagaimana pola interaksi antara hari kerja (_workingday_) dan musim terhadap jumlah penyewaan?
3. Bagaimana perbedaan perilaku antara pengguna _casual_ dan _registered_ berdasarkan kategori waktu (Pagi, Siang, Sore, Malam)?

## Struktur Direktori

- `/data`: Berisi dataset mentah (`day.csv` dan `hour.csv`).
- `/dashboard`: Berisi file Python untuk Streamlit (`dashboard.py`) dan dataset yang sudah dibersihkan (`day_data.csv` dan `hour_data.csv`).
- `notebook.ipynb`: Jupyter Notebook yang berisi proses Data Wrangling, Exploratory Data Analysis (EDA), dan visualisasi data.
- `requirements.txt`: Daftar _library_ Python yang dibutuhkan untuk menjalankan proyek ini.
- `url.txt`: Tautan dashboard

## Cara Menjalankan Dashboard (Lokal)

### 1. Persiapan Environment

Buka terminal dan jalankan perintah berikut:

```
# Membuat virtual environment bernama 'env'
python -m venv env

# Mengaktifkan virtual environment (Windows)
env\Scripts\activate

# Mengaktifkan virtual environment (Mac/Linux)
source env/bin/activate
```

### 2. Menjalankan Streamlit

```
streamlit run dashboard.py
```
