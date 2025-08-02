import requests
from requests.auth import HTTPDigestAuth
from urllib3.exceptions import InsecureRequestWarning
import os
import csv
from dotenv import load_dotenv
import re
from pathlib import Path
from datetime import datetime 

# Ignorar advertencias SSL
requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

# Cargar variables de entorno
load_dotenv()
USERNAME = os.getenv("IDX_USER")
PASSWORD = os.getenv("IDX_PASS")

# Leer lista de IPs
BASE_DIR = Path(__file__).resolve().parent
IP_FILE = BASE_DIR / "data" / "ips.txt"
OUTPUT_FILE = BASE_DIR / "output" / "vswr_threshold_values.csv"

# Crear nombre dinámico con timestamp
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)
OUTPUT_FILE = OUTPUT_DIR / f"vswr_threshold_values_{timestamp}.csv"

try:
    with open(IP_FILE, "r") as f:
        ip_list = [line.strip() for line in f if line.strip()]
except FileNotFoundError:
    print(f"❌ Archivo '{IP_FILE}' no encontrado.")
    exit(1)

# === PROCESO DE LECTURA DE VSWR ===

results = []

for ip in ip_list:
    url = f"https://{ip}/rfidsettings.html"
    print(f"🔍 Leyendo VSWR de {ip}...", end=" ")
    try:
        response = requests.get(url, auth=HTTPDigestAuth(USERNAME, PASSWORD), verify=False, timeout=5)
        if response.status_code == 200:
            html = response.text
            # Buscar el valor dentro de initVSWRThreshold(document.llrp, <VALOR>);
            match = re.search(r"initVSWRThreshold\(document\.llrp,\s*(\d+)\);", html)
            if match:
                vswr = match.group(1)
                print(f"✅ {vswr} dB")
                results.append({"IP": ip, "VSWR Threshold (dB)": vswr})
            else:
                print("⚠️ No encontrado")
                results.append({"IP": ip, "VSWR Threshold (dB)": "Not Found"})
        else:
            print(f"❌ HTTP {response.status_code}")
            results.append({"IP": ip, "VSWR Threshold (dB)": f"HTTP {response.status_code}"})
    except Exception as e:
        print(f"❌ Error: {e}")
        results.append({"IP": ip, "VSWR Threshold (dB)": str(e)})

# Guardar resultados
with open(OUTPUT_FILE, mode='w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=["IP", "VSWR Threshold (dB)"])
    writer.writeheader()
    for row in results:
        writer.writerow(row)

print(f"\n📄 Resultados guardados en '{OUTPUT_FILE}'")