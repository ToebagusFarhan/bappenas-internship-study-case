import os
import psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Database connection
PG_DSN = os.getenv("PG_DSN","postgresql://dw_admin:dw_admin123?@localhost:5433/sippp_db")

def get_db_connection():
    """Create a database connection"""
    conn = psycopg2.connect(PG_DSN)
    return conn

@app.route('/api/sippp', methods=['GET'])
def get_sippp_data():
    """Get SIPPP data from all 4 tables and format according to the required JSON structure"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Get all RKPD data
        cursor.execute("SELECT * FROM rkpd_kegiatan")
        rkpd_data = cursor.fetchall()
        
        result = []
        
        for rkpd in rkpd_data:
            # Get SIPPP usulan data related to this RKPD
            cursor.execute("SELECT * FROM sippp_usulan WHERE sippp_rkpd_id = %s", (rkpd['sippp_rkpd_id'],))
            usulan_data = cursor.fetchall()
            
            # Format the main record with get_data_time at the beginning
            record = {
                "get_data_time": datetime.now().strftime('%a, %d %b %Y %H:%M:%S GMT'),
                "hasilkegiatan": rkpd.get('hasilkegiatan', '-'),
                "indikatorsubkegiatan": rkpd.get('indikatorsubkegiatan', ''),
                "jeniscoa": rkpd.get('jeniscoa', ''),
                "kode_lokasi": rkpd.get('kode_lokasi', '-'),
                "kodedata": rkpd.get('kodedata', ''),
                "kodefungsi": rkpd.get('kodefungsi', '-'),
                "kodekegiatan": rkpd.get('kodekegiatan', ''),
                "kodepemda": rkpd.get('kodepemda', ''),
                "kodeprogram": rkpd.get('kodeprogram', ''),
                "kodeprovinsi": rkpd.get('kodeprovinsi', ''),
                "kodesatker": rkpd.get('kodesatker', ''),
                "kodeskpd": rkpd.get('kodeskpd', ''),
                "kodesubfungsi": rkpd.get('kodesubfungsi', '-'),
                "kodesubkegiatan": rkpd.get('kodesubkegiatan', ''),
                "kodesumberdana": rkpd.get('kodesumberdana', ''),
                "kodeunitskpd": rkpd.get('kodeunitskpd', ''),
                "kodeurusanpelaksana": rkpd.get('kodeurusanpelaksana', ''),
                "kodeurusanprogram": rkpd.get('kodeurusanprogram', ''),
                "nama_lokasi": rkpd.get('nama_lokasi', '-'),
                "namaaplikasi": rkpd.get('namaaplikasi', ''),
                "namafungsi": rkpd.get('namafungsi', '-'),
                "namajadwal": rkpd.get('namajadwal', ''),
                "namakegiatan": rkpd.get('namakegiatan', ''),
                "namaoutcome": rkpd.get('namaoutcome', '-'),
                "namaoutput": rkpd.get('namaoutput', '-'),
                "namapemda": rkpd.get('namapemda', ''),
                "namaprogram": rkpd.get('namaprogram', ''),
                "namaprovinsi": rkpd.get('namaprovinsi', ''),
                "namaskpd": rkpd.get('namaskpd', ''),
                "namasubfungsi": rkpd.get('namasubfungsi', '-'),
                "namasubkegiatan": rkpd.get('namasubkegiatan', ''),
                "namasumberdana": rkpd.get('namasumberdana', ''),
                "namatahapan": rkpd.get('namatahapan', ''),
                "namaunitskpd": rkpd.get('namaunitskpd', ''),
                "namaurusanpelaksana": rkpd.get('namaurusanpelaksana', ''),
                "namaurusanprogram": rkpd.get('namaurusanprogram', ''),
                "nilaipagu": str(rkpd.get('nilaipagu', 0)),
                "nomorperda": rkpd.get('nomorperda', '-'),
                "nomorperkada": rkpd.get('nomorperkada', '-'),
                "pengembangaplikasi": rkpd.get('pengembangaplikasi', ''),
                "rpjmdtahunakhir": str(rkpd.get('rpjmdtahunakhir', '')),
                "rpjmdtahunawal": str(rkpd.get('rpjmdtahunawal', '')),
                "satuanhasilkegiatan": rkpd.get('satuanhasilkegiatan', '-'),
                "satuanindikatorsubkegiatan": rkpd.get('satuanindikatorsubkegiatan', ''),
                "satuanoutcome": rkpd.get('satuanoutcome', '-'),
                "satuanoutput": rkpd.get('satuanoutput', '-'),
                "tahun": str(rkpd.get('tahun', '')),
                "tanggalperda": rkpd.get('tanggalperda').isoformat() if rkpd.get('tanggalperda') else None,
                "tanggalperkada": rkpd.get('tanggalperkada').isoformat() if rkpd.get('tanggalperkada') else None,
                "targethasilkegiatan": rkpd.get('targethasilkegiatan', '-'),
                "targetoutcome": rkpd.get('targetoutcome', '-'),
                "targetoutput": rkpd.get('targetoutput', '-'),
                "targetsubkegiatan": rkpd.get('targetsubkegiatan', ''),
                "sippp_rkpd_id": str(rkpd['sippp_rkpd_id']),
                "SIPPP": []
            }
            
            # Add SIPPP usulan data with related lokasi and data_dukung
            for usulan in usulan_data:
                # Get lokasi data for this usulan
                cursor.execute("SELECT * FROM sippp_lokasi WHERE sippp_usulan_id = %s", (usulan['sippp_usulan_id'],))
                lokasi_data = cursor.fetchone()
                
                # Get data_dukung for this usulan
                cursor.execute("SELECT * FROM sippp_data_dukung WHERE sippp_usulan_id = %s", (usulan['sippp_usulan_id'],))
                data_dukung_data = cursor.fetchone()
                
                sippp_record = {
                    "sippp_usulan_id": usulan['sippp_usulan_id'],
                    "tahun": str(usulan.get('tahun', '')),
                    "pemda_kode": usulan.get('pemda_kode', ''),
                    "subkegiatan_kode": usulan.get('subkegiatan_kode', ''),
                    "unitskpd_kode": usulan.get('unitskpd_kode'),
                    "misi_id": usulan.get('misi_id', ''),
                    "program_percepatan_id": usulan.get('program_percepatan_id', ''),
                    "subprogram_percepatan_id": usulan.get('subprogram_percepatan_id', ''),
                    "status_usulan_id": usulan.get('status_usulan_id', ''),
                    "status_usulan_nama": usulan.get('status_usulan_nama', ''),
                    "status_musrenbang_id": usulan.get('status_musrenbang_id', ''),
                    "status_musrenbang_nama": usulan.get('status_musrenbang_nama', ''),
                    "kelompok_id": usulan.get('kelompok_id', ''),
                    "kelompok_nama": usulan.get('kelompok_nama', ''),
                    "kewenangan_id": usulan.get('kewenangan_id', ''),
                    "kewenangan_nama": usulan.get('kewenangan_nama', ''),
                    "klasifikasi_belanja_id": usulan.get('klasifikasi_belanja_id', ''),
                    "klasifikasi_belanja_nama": usulan.get('klasifikasi_belanja_nama', ''),
                    "sumber_dana_id": usulan.get('sumber_dana_id', ''),
                    "sumber_dana_nama": usulan.get('sumber_dana_nama', ''),
                    "volume": usulan.get('volume', ''),
                    "satuan_id": usulan.get('satuan_id', ''),
                    "satuan_nama": usulan.get('satuan_nama', ''),
                    "pagu_anggaran": str(usulan.get('pagu_anggaran', 0)),
                    "volume_final": usulan.get('volume_final'),
                    "satuan_id_final": usulan.get('satuan_id_final'),
                    "satuan_nama_final": usulan.get('satuan_nama_final'),
                    "pagu_anggaran_final": str(usulan.get('pagu_anggaran_final', 0)) if usulan.get('pagu_anggaran_final') else None,
                    "sipd_skpd_id": usulan.get('sipd_skpd_id'),
                    "keterangan": usulan.get('keterangan', ''),
                    "ruas": usulan.get('ruas'),
                    "file_rab": usulan.get('file_rab', ''),
                    "file_kak": usulan.get('file_kak', ''),
                    "sippp_rkpd_id": str(usulan['sippp_rkpd_id']),
                    "lokasi": dict(lokasi_data) if lokasi_data else None,
                    "data_dukung": dict(data_dukung_data) if data_dukung_data else None
                }
                
                record["SIPPP"].append(sippp_record)
            
            result.append(record)
        
        cursor.close()
        conn.close()
        
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint that also verifies database connection"""
    try:
        # Test database connection
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()
        cursor.close()
        conn.close()
        
        return jsonify({
            "status": "200 OK",
            "database": "connected",
            "timestamp": datetime.now().strftime('%a, %d %b %Y %H:%M:%S GMT')
        })
    except Exception as e:
        return jsonify({
            "status": "500 ERROR",
            "database": "disconnected",
            "error": str(e),
            "timestamp": datetime.now().strftime('%a, %d %b %Y %H:%M:%S GMT')
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=4200)