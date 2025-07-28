# main.py (Versión final y limpia)

import yaml
# Importamos solo las funciones orquestadoras de alto nivel
from api_modules.catalyst_api import get_all_catalyst_devices
from api_modules.vmanage_api import get_all_vmanage_devices

def load_config(path='config.yaml'):
    """Carga la configuración desde un archivo YAML."""
    try:
        with open(path, 'r') as file:
            return yaml.safe_load(file)
    except FileNotFoundError:
        print(f"ERROR: El archivo de configuración '{path}' no fue encontrado.")
        return None
    except yaml.YAMLError as e:
        print(f"ERROR: Error al parsear el archivo YAML: {e}")
        return None

def main():
    """Función principal que orquesta las llamadas a las APIs."""
    config = load_config()
    if not config:
        return

    # --- Sección de Cisco Catalyst Center ---
    print("\n--- Procesando Cisco Catalyst Center ---")
    catalyst_config = config.get('catalyst_center')
    if catalyst_config:
        # ¡Una sola llamada para obtener los dispositivos!
        catalyst_devices = get_all_catalyst_devices(catalyst_config)
        if catalyst_devices:
            print("\nDispositivos de Catalyst Center:")
            for device in catalyst_devices:
                print(f"  - Hostname: {device.get('hostname', 'N/A')}, IP: {device.get('managementIpAddress', 'N/A')}")
    else:
        print("INFO: No se encontró configuración para Catalyst Center.")

    # --- Sección de Cisco vManage (SD-WAN) ---
    print("\n--- Procesando Cisco vManage (SD-WAN) ---")
    vmanage_config = config.get('vmanage')
    if vmanage_config:
        # ¡Una sola llamada aquí también!
        vmanage_devices = get_all_vmanage_devices(vmanage_config)
        if vmanage_devices:
            print("\nDispositivos de vManage:")
            for device in vmanage_devices:
                print(f"  - Hostname: {device.get('host-name', 'N/A')}, System IP: {device.get('system-ip', 'N/A')}")
    else:
        print("INFO: No se encontró configuración para vManage.")


if __name__ == "__main__":
    print("--- Iniciando Script de Automatización de Red ---")
    main()
    print("\n--- Script finalizado ---")