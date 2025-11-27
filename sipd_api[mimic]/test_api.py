import requests
import json

# Base URL untuk API
BASE_URL = "http://localhost:2025/api"

def test_health_check():
    """Test endpoint health check"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        print("Health Check:")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        print("-" * 50)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

def test_get_all_data():
    """Test endpoint get all data"""
    try:
        response = requests.get(f"{BASE_URL}/sipd")
        print("Get All Data:")
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Total Records: {data.get('total_records', 0)}")
        print(f"First Record: {json.dumps(data.get('data', [{}])[0], indent=2, ensure_ascii=False)}")
        print("-" * 50)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

def test_get_by_kodedata(kodedata=1):
    """Test endpoint get data by kodedata"""
    try:
        response = requests.get(f"{BASE_URL}/sipd/{kodedata}")
        print(f"Get Data by Kode Data ({kodedata}):")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        print("-" * 50)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

def test_get_by_program(kodeprogram="1.02.03"):
    """Test endpoint get data by kodeprogram"""
    try:
        response = requests.get(f"{BASE_URL}/sipd/program/{kodeprogram}")
        print(f"Get Data by Kode Program ({kodeprogram}):")
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Total Records: {data.get('total_records', 0)}")
        print("-" * 50)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

def test_get_by_pemda(kodepemda="91.01"):
    """Test endpoint get data by kodepemda"""
    try:
        response = requests.get(f"{BASE_URL}/sipd/pemda/{kodepemda}")
        print(f"Get Data by Kode Pemda ({kodepemda}):")
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Total Records: {data.get('total_records', 0)}")
        print("-" * 50)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

def test_get_by_tahun(tahun=2026):
    """Test endpoint get data by tahun"""
    try:
        response = requests.get(f"{BASE_URL}/sipd/tahun/{tahun}")
        print(f"Get Data by Tahun ({tahun}):")
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Total Records: {data.get('total_records', 0)}")
        print("-" * 50)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    print("Testing SIPD API")
    print("=" * 50)
    
    # Jalankan semua test
    test_health_check()
    test_get_all_data()
    test_get_by_kodedata(1)
    test_get_by_program("1.02.03")
    test_get_by_pemda("91.01")
    test_get_by_tahun(2026)
    
    print("Testing completed!")