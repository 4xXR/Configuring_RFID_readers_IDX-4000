import requests
from requests.auth import HTTPDigestAuth
from urllib3.exceptions import InsecureRequestWarning
import csv
import os
from dotenv import load_dotenv

# Ignorar advertencias SSL (por certificados no válidos en lectores)
requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

# Cargar credenciales desde .env
load_dotenv()
USERNAME = os.getenv("IDX_USER")
PASSWORD = os.getenv("IDX_PASS")

# Leer lista de IPs desde archivo externo
IP_FILE = "data/ips.txt"
try:
    with open(IP_FILE, "r") as f:
        ip_list = [line.strip() for line in f if line.strip()]
except FileNotFoundError:
    print(f"❌ Archivo '{IP_FILE}' no encontrado. Crea uno con una IP por línea.")
    exit(1)

# === PROCESO ===

results = []

for ip in ip_list:
    url = f"https://{ip}/index.html"
    print(f"🔎 Consultando {ip} ...", end=" ")

    try:
        response = requests.get(url, auth=HTTPDigestAuth(USERNAME, PASSWORD), verify=False, timeout=5)
        if response.status_code == 200:
            html = response.text
            fw = None
            pc = None

            if "Application Firmware:" in html:
                fw = html.split("Application Firmware:")[1].split("<")[0].strip()

            if "Product Code:" in html:
                pc = html.split("Product Code:")[1].split("<")[0].strip()

            results.append({
                "IP": ip,
                "Firmware Version": fw or "Not Found",
                "Product Code": pc or "Not Found"
            })
            print("✅ OK")
        else:
            results.append({
                "IP": ip,
                "Firmware Version": "Error",
                "Product Code": f"HTTP {response.status_code}"
            })
            print(f"❌ HTTP {response.status_code}")

    except Exception as e:
        results.append({
            "IP": ip,
            "Firmware Version": "Error",
            "Product Code": str(e)
        })
        print(f"❌ Error: {e}")

# === GUARDAR RESULTADOS ===

csv_file = "idx4000_firmware_results.csv"
with open(csv_file, mode='w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=["IP", "Firmware Version", "Product Code"])
    writer.writeheader()
    for row in results:
        writer.writerow(row)

print(f"\n✅ Resultados guardados en '{csv_file}'")
