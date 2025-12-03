import requests
import time
import subprocess
import sys
import os

def test_api():
    # Start the API server in a subprocess
    print("Starting API server...")
    # Using the full path to python executable
    python_exe = sys.executable
    process = subprocess.Popen([python_exe, "-m", "uvicorn", "api:app", "--port", "8000"])
    
    try:
        # Wait for server to start
        time.sleep(5)
        
        # Test cases
        test_names = ["Berham", "برهةم", "UnknownName", "William"]
        
        for name in test_names:
            print(f"\nTesting name: {name}")
            try:
                response = requests.post("http://127.0.0.1:8000/standardize", json={"name": name})
                if response.status_code == 200:
                    print("Response:", response.json())
                else:
                    print("Error:", response.status_code, response.text)
            except Exception as e:
                print(f"Request failed: {e}")
                
    finally:
        # Kill the server
        print("\nStopping API server...")
        process.terminate()
        process.wait()

if __name__ == "__main__":
    test_api()
