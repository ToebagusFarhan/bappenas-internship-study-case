# SIPD REST API

REST API sederhana menggunakan Flask untuk melayani data SIPD.

## Instalasi

```bash
pip install -r requirements.txt
```

## Menjalankan

```bash
python app.py
```

API berjalan di `http://localhost:5000`

## Endpoint

### 1. Health Check
- `GET /api/health` - Cek status API

### 2. Get All Data
- `GET /api/sipd` - Mendapatkan semua data SIPD

### 3. Get by Kode Data
- `GET /api/sipd/{kodedata}` - Mendapatkan data berdasarkan kodedata

### 4. Get by Program
- `GET /api/sipd/program/{kodeprogram}` - Mendapatkan data berdasarkan kodeprogram

### 5. Get by Pemda
- `GET /api/sipd/pemda/{kodepemda}` - Mendapatkan data berdasarkan kodepemda

### 6. Get by Tahun
- `GET /api/sipd/tahun/{tahun}` - Mendapatkan data berdasarkan tahun

## Contoh Response

```json
{
    "status": "success",
    "message": "Data SIPD berhasil diambil",
    "data": [...],
    "total_records": 85
}