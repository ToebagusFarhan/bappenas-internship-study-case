from app import app
import os

if __name__ == '__main__':
    # Konfigurasi environment
    debug_mode = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    host = os.environ.get('FLASK_HOST', '0.0.0.0')
    port = int(os.environ.get('FLASK_PORT', 5000))
    
    print(f"Starting SIPD API...")
    print(f"Debug Mode: {debug_mode}")
    print(f"Host: {host}")
    print(f"Port: {port}")
    print(f"Access API at: http://{host}:{port}/api")
    print(f"Health Check: http://{host}:{port}/api/health")
    
    app.run(debug=debug_mode, host=host, port=port)