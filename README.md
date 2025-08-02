# 📡 IDX-4000 Automation Toolkit

Automatización en Python para la gestión remota de lectores RFID **Sensormatic IDX-4000**, incluyendo verificación de firmware, lectura y configuración del umbral VSWR.

---

## 🧰 Requisitos

- Python 3.8+
- Librerías:
  - `requests`
  - `python-dotenv`
  - `urllib3`
- Archivo `.env` con credenciales de acceso.
- Archivo `data/ips.txt` con las IPs, una por línea.

---

## 📁 Estructura del Proyecto

```
.
├── data/
│   └── ips.txt
├── output/
│   └── vswr_threshold_values_<timestamp>.csv
│   └── vswr_applied_results_<timestamp>.csv
│   └── idx4000_firmware_results.csv
├── .env
├── check_firmware_idx4000.py
├── vswr_current_value.py
├── set_cswr_3_all.py
└── README.md
```

---

## 🔍 1. Verificación de Firmware (`check_firmware_idx4000.py`)

Consulta el firmware y código de producto de cada IDX-4000 desde su interfaz web.

- Autenticación HTTP Digest
- URL objetivo: `/index.html`
- Salida: `idx4000_firmware_results.csv`

---

## 📊 2. Lectura del umbral VSWR (`vswr_current_value.py`)

Lee el valor actual configurado de VSWR desde `/rfidsettings.html`.

- Analiza el HTML y extrae el valor con regex.
- Cada ejecución guarda un CSV con fecha/hora:
  ```
  output/vswr_threshold_values_YYYYMMDD_HHMMSS.csv
  ```

---

## 🛠 3. Aplicación de VSWR (`set_cswr_3_all.py`)

Envía un `POST` al endpoint `/cgi-bin/llrp.cgi` para configurar VSWR = 0.

- Payload:
  ```text
  VSWR_Th=0
  applyNow=on
  ```
- Resultados detallados por IP en CSV con timestamp:
  ```
  output/vswr_applied_results_YYYYMMDD_HHMMSS.csv
  ```

---

## ⚙️ Uso

```bash
python check_firmware_idx4000.py
python vswr_current_value.py
python set_cswr_3_all.py
```

---

## 🧪 Notas

- Se ignoran advertencias SSL porque los lectores usan certificados no válidos.
- Asegúrate de que la red permita conectividad directa a las IPs especificadas.
