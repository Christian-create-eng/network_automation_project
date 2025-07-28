# api_modules/vmanage_api.py (Versión mejorada)

import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# --- Funciones internas ---

def get_vmanage_session(vmanage_config):
    """Autentica y devuelve un objeto de sesión con la cookie."""
    auth_url = f"{vmanage_config['base_url']}/j_security_check"
    payload = {
        'j_username': vmanage_config['username'],
        'j_password': vmanage_config['password']
    }
    
    session = requests.Session()
    
    print("INFO: Autenticando en vManage...")
    try:
        response = session.post(url=auth_url, data=payload, verify=False)
        response.raise_for_status()
        
        if '<html>' in response.text:
            print("ERROR: Falló la autenticación en vManage. Revisa las credenciales.")
            return None
        
        print("SUCCESS: Autenticación en vManage exitosa.")
        return session

    except requests.exceptions.RequestException as e:
        print(f"ERROR: No se pudo conectar a vManage. {e}")
        return None

def get_device_list(session, base_url):
    """Obtiene la lista de dispositivos usando la sesión autenticada."""
    device_list_url = f"{base_url}/dataservice/device"
    
    print("INFO: Obteniendo lista de dispositivos de vManage...")
    try:
        response = session.get(url=device_list_url, verify=False)
        response.raise_for_status()
        
        devices = response.json().get('data', [])
        print(f"SUCCESS: Se encontraron {len(devices)} dispositivos en vManage.")
        return devices

    except requests.exceptions.RequestException as e:
        print(f"ERROR: No se pudo obtener la lista de dispositivos de vManage. {e}")
        return None

# --- Función principal para este módulo ---

def get_all_vmanage_devices(vmanage_config):
    """
    Función orquestadora para obtener todos los dispositivos de vManage.
    """
    # 1. Obtener la sesión
    session = get_vmanage_session(vmanage_config)
    
    # 2. Si tenemos sesión, obtener los dispositivos
    if session:
        devices = get_device_list(session, vmanage_config['base_url'])
        return devices
        
    return None
    
    