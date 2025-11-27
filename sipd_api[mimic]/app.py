from flask import Flask, jsonify
import json

app = Flask(__name__)

# Load data from JSON file
def load_sipd_data():
    try:
        with open('data/test_data.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
        return data
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

@app.route('/api/sipd', methods=['GET'])
def get_sipd_data():
    """
    Endpoint untuk mendapatkan semua data SIPD
    """
    data = load_sipd_data()
    return jsonify({
        'status': 'success',
        'message': 'Data SIPD berhasil diambil',
        'data': data,
        'total_records': len(data)
    })

@app.route('/api/sipd/<int:kodedata>', methods=['GET'])
def get_sipd_by_kodedata(kodedata):
    """
    Endpoint untuk mendapatkan data SIPD berdasarkan kodedata
    """
    data = load_sipd_data()
    
    # Cari data berdasarkan kodedata
    result = next((item for item in data if item.get('kodedata') == kodedata), None)
    
    if result:
        return jsonify({
            'status': 'success',
            'message': f'Data dengan kodedata {kodedata} ditemukan',
            'data': result
        })
    else:
        return jsonify({
            'status': 'error',
            'message': f'Data dengan kodedata {kodedata} tidak ditemukan'
        }), 404

@app.route('/api/sipd/program/<string:kodeprogram>', methods=['GET'])
def get_sipd_by_program(kodeprogram):
    """
    Endpoint untuk mendapatkan data SIPD berdasarkan kodeprogram
    """
    data = load_sipd_data()
    
    # Filter data berdasarkan kodeprogram
    result = [item for item in data if item.get('kodeprogram') == kodeprogram]
    
    if result:
        return jsonify({
            'status': 'success',
            'message': f'Data dengan kodeprogram {kodeprogram} ditemukan',
            'data': result,
            'total_records': len(result)
        })
    else:
        return jsonify({
            'status': 'error',
            'message': f'Data dengan kodeprogram {kodeprogram} tidak ditemukan'
        }), 404

@app.route('/api/sipd/pemda/<string:kodepemda>', methods=['GET'])
def get_sipd_by_pemda(kodepemda):
    """
    Endpoint untuk mendapatkan data SIPD berdasarkan kodepemda
    """
    data = load_sipd_data()
    
    # Filter data berdasarkan kodepemda
    result = [item for item in data if item.get('kodepemda') == kodepemda]
    
    if result:
        return jsonify({
            'status': 'success',
            'message': f'Data dengan kodepemda {kodepemda} ditemukan',
            'data': result,
            'total_records': len(result)
        })
    else:
        return jsonify({
            'status': 'error',
            'message': f'Data dengan kodepemda {kodepemda} tidak ditemukan'
        }), 404

@app.route('/api/sipd/tahun/<int:tahun>', methods=['GET'])
def get_sipd_by_tahun(tahun):
    """
    Endpoint untuk mendapatkan data SIPD berdasarkan tahun
    """
    data = load_sipd_data()
    
    # Filter data berdasarkan tahun
    result = [item for item in data if item.get('tahun') == tahun]
    
    if result:
        return jsonify({
            'status': 'success',
            'message': f'Data dengan tahun {tahun} ditemukan',
            'data': result,
            'total_records': len(result)
        })
    else:
        return jsonify({
            'status': 'error',
            'message': f'Data dengan tahun {tahun} tidak ditemukan'
        }), 404

@app.route('/api/health', methods=['GET'])
def health_check():
    """
    Endpoint untuk health check
    """
    return jsonify({
        'status': 'healthy',
        'message': 'API SIPD berjalan dengan baik',
        'lam':'bo'
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'status': 'error',
        'message': 'Endpoint tidak ditemukan'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'status': 'error',
        'message': 'Terjadi kesalahan pada server'
    }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=2025)