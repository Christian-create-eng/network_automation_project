# api_modules/catalyst_api.py (Versión mejorada)

import requests
import urllib3

# Desactivamos las advertencias de seguridad (lo mantenemos, es útil para labs)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# --- Funciones internas (los "ladrillos") ---

def get_catalyst_token(config):
    """
    Obtiene un token de autenticación de Catalyst Center.
    Ahora recibe el diccionario de configuración completo para mayor limpieza.
    """
    url = f"{config['base_url']}/dna/system/api/v1/auth/token"
    username = config['username']
    password = config['password']
    
    print("INFO: Autenticando en Catalyst Center...")
    
    try:
        response = requests.post(url, auth=(username, password), verify=False)
        response.raise_for_status()
        
        token = response.json().get("Token")
        if token:
            print("SUCCESS: Token de Catalyst Center obtenido.")
            return token
        else:
            print("ERROR: La respuesta no contenía un token.")
            return None

    except requests.exceptions.RequestException as err:
        print(f"ERROR: Falló la obtención del token de Catalyst Center: {err}")
        return None

def get_device_list(base_url, token):
    """
    Obtiene la lista de dispositivos de red usando el token.
    (Renombrada de get_catalyst_devices a get_device_list para ser más genérica internamente)
    """
    url = f"{base_url}/dna/intent/api/v1/network-device"
    headers = {"X-Auth-Token": token}
    
    print("INFO: Obteniendo lista de dispositivos de Catalyst Center...")
    try:
        response = requests.get(url, headers=headers, verify=False)
        response.raise_for_status()
        
        devices = response.json().get("response")
        print(f"SUCCESS: Se encontraron {len(devices)} dispositivos en Catalyst Center.")
        return devices
    
    except requests.exceptions.RequestException as err:
        print(f"ERROR: No se pudo obtener la lista de dispositivos de Catalyst Center: {err}")
        return None

# --- Función principal para este módulo (la que usará main.py) ---

def get_all_catalyst_devices(catalyst_config):
    """
    Función orquestadora para obtener todos los dispositivos de Catalyst Center.
    Esta es la única función que main.py necesita llamar.
    """
    # 1. Obtener el token
    token = get_catalyst_token(catalyst_config)
    
    # 2. Si tenemos token, obtener los dispositivos
    if token:
        devices = get_device_list(catalyst_config['base_url'], token)
        return devices
    
    # Si algo falla, devuelve None
    return None