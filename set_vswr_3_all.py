import requests
from requests.auth import HTTPDigestAuth
from urllib3.exceptions import InsecureRequestWarning
from pathlib import Path
from dotenv import load_dotenv
import os
import csv
from datetime import datetime

# === CONFIGURACIÓN BASE ===
BASE_DIR = Path(__file__).resolve().parent
IP_FILE = BASE_DIR / "data" / "ips.txt"

# Crear nombre dinámico con timestamp
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)
OUTPUT_FILE = OUTPUT_DIR / f"vswr_applied_results_{timestamp}.csv"

# === SEGURIDAD: Cargar credenciales desde .env ===
load_dotenv()
USERNAME = os.getenv("IDX_USER")
PASSWORD = os.getenv("IDX_PASS")

if not USERNAME or not PASSWORD:
    print("❌ Faltan las variables IDX_USER o IDX_PASS en .env")
    exit(1)

# Ignorar advertencias de certificado
requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

# === Leer IPs ===
try:
    with open(IP_FILE, 'r') as f:
        ip_list = [line.strip() for line in f if line.strip()]
except FileNotFoundError:
    print(f"❌ No se encontró el archivo de IPs: {IP_FILE}")
    exit(1)

# === Enviar VSWR_Th = 0 ===
def aplicar_vswr(ip):
    url = f"https://{ip}/cgi-bin/llrp.cgi"
    payload = {
        "VSWR_Th": "0",
        "applyNow": "on"
    }
    try:
        resp = requests.post(url, auth=HTTPDigestAuth(USERNAME, PASSWORD), data=payload, verify=False, timeout=5)
        if resp.status_code == 200:
            return "Success"
        else:
            return f"HTTP {resp.status_code}"
    except Exception as e:
        return f"Error: {e}"
    
# === Proceso principal ===
resultados = []

print(f"🔧 Aplicando VSWR = 0 a {len(ip_list)} RFID readers...\n")

for ip in ip_list:
    resultado = aplicar_vswr(ip)
    print(f"{ip} → {resultado}")
    resultados.append({"IP":ip, "VSWR_Result": resultado})

# === Guardar log CSV ===
with open(OUTPUT_FILE, mode='w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=["IP", "VSWR_Result"])
    writer.writeheader()
    for row in resultados:
        writer.writerow(row)

print(f"\n ✅ Resultados guardados en: {OUTPUT_FILE}")
