import yaml
import json
from api_modules import catalyst_api #Importamos nuestro nuevo modulo.


#Carga la configuracion desde un archivo YAML
def load_config(path="config.yaml"):
    try:
        with open(path, 'r') as file:
            return yaml.safe_load(file)
    except FileNotFoundError:
        print(f"Error: El archivo de configuracion '{path}' no fue encontrado.")
        return None
    
    
if __name__ == "__main__":
    print("---Iniciando Script de Automatizacion de Red ---")
    config = load_config()
    
    if config:
        print("Configuracion cargada exitosamente.")
        
        catalyst_config = config.get('catalyst_center',{})
        cat_base_url = catalyst_config.get('base_url')
        cat_username = catalyst_config.get('username')
        cat_password = catalyst_config.get('password')
        
        if cat_base_url and cat_username and cat_password:
            print("\Intentando conectar con catalyst center...")
            
            token = catalyst_api.get_catalyst_token(cat_base_url, cat_username, cat_password)
            
            if token:
                devices = catalyst_api.get_catalyst_devices(cat_base_url, token)
                
                if devices:
                    print(f"Se encontraron {len(devices)} dispositivos en Catalyst Center")
                    print("---Lista de dispositivos---")
                    print(json.dumps(devices, indent=2))
                    
        else:
            print("Falta configuracion para Catalyst Center en config.yaml")
    
    print("---Script finalizado---")
            
            
            
        