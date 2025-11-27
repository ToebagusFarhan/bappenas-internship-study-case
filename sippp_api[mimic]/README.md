# SIPPP API

A Flask REST API that serves data from 4 PostgreSQL tables (rkpd_kegiatan, sippp_usulan, sippp_lokasi, sippp_data_dukung) in a specific JSON format.

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Configure your database connection in `.env` file:

```
PG_DSN=postgresql://dw_admin:dw_admin123?@localhost:5433/sippp_db
```

3. Run the application:

```bash
python app.py
```

## API Endpoints

### GET /api/sippp-data

Returns all SIPPP data from the database formatted according to the required JSON structure.

### GET /api/health

Health check endpoint to verify the API is running.

## Database Schema

The API connects to 4 tables:

1. `rkpd_kegiatan` - Main RKPD activity data
2. `sippp_usulan` - SIPPP proposal data
3. `sippp_lokasi` - Location data (1-to-1 with sippp_usulan)
4. `sippp_data_dukung` - Supporting data (1-to-1 with sippp_usulan)

## Response Format

The API returns data in the exact format specified in `SIPPP(BAPPENAS)_ke_SIKD(KEMENKEU).json`.
