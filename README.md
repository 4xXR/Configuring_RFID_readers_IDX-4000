## 📡 IDX-4000 RFID Reader Manager

Este proyecto en Python permite automatizar dos tareas clave para lectores RFID IDX-4000:

1. 🔍 Obtener la versión de firmware y el Product Code de cada lector.
2. ⚙️ Configurar el valor de VSWR (Reverse Power Threshold) a 3 dB en múltiples dispositivos automáticamente.

---

### 📁 Estructura del proyecto

```
idx4000-manager/
├── data/
│   └── ip_list.txt           # Lista de IPs, una por línea
├── .env                      
├── get_firmware_info.py      # Script para obtener firmware y product code
├── set_vswr_threshold.py     # Script para aplicar VSWR = 3
├── output/
│   ├── idx4000_firmware_results.csv
│   └── vswr_config_results.csv
└── README.md
```
---

### 📦 Requisitos

Instala las dependencias necesarias con:

```bash
pip install -r requirements.txt
```
---

### 🛠️ Uso

#### 1. Obtener firmware y product code

```bash
python get_firmware_info.py
```

Esto creará un archivo `output/idx4000_firmware_results.csv` con información como firmware version and product code de cada reader:

```

```

#### 2. Aplicar configuración VSWR = 3

```bash
python set_vswr_threshold.py
```

Esto enviará un POST a cada dispositivo compatible y registrará los resultados en `output/vswr_config_results.csv`:

```
IP,VSWR_Result
10.x.y.z,Success
...
```

---

### ✅ Recomendaciones

- Verifica la versión de firmware antes de aplicar la configuración. Algunas versiones antiguas no permiten cambiar el valor de VSWR.
- Asegúrate de estar en una red confiable, ya que el script desactiva la verificación de certificados SSL (`verify=False`).
- Revisa los logs generados para diagnosticar errores de red o autenticación.

---

### 🧪 Pruebas

Ambos scripts tienen manejo básico de errores: timeout, autenticación fallida y dispositivos fuera de línea.

Puedes ampliar con:
- Validaciones de versión mínima compatible
- Reintentos en fallos de red
- Logging más detallado

---

### 📄 Licencia

MIT License. Uso libre bajo tu propio riesgo.