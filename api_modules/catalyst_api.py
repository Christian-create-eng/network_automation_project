import json #Importamos json para imprimir bonito.
import requests
import urllib3 #bibilioteca cliente HTTP para python.
#Solo los dict tienen el metodo get, las listas no. <<<------------------------
#Tengo dos maneras de acceder a los valores dentro de mi dict:   mi_diccionario.get('mi_clave') o mi_diccionario['mi_clave']
#Si el metodo json() me regresara una lista, debo acceder por subindices mi_lista[0]

"""
response.headers: Es un atributo que te da las cabeceras en un formato similar a un diccionario.
response.text: Es un atributo que te da el cuerpo (body) crudo de la respuesta como una cadena de texto.
response.content: Es un atributo que te da el cuerpo crudo como bytes (útil para imágenes, PDFs, etc.).
"""

#Desactivamos las advertencias de seguridad por certificados en SSL en entornos de Laboratorio.
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)



#Obtenemos un token de autenticacion de catalyst center.
def get_catalyst_token(base_url,username,password):
    url=f"{base_url}/dna/system/api/v1/auth/token"
    
    print("\n--1. Obteniendo Token ---")
    print(f"[*]Haciendo un POST request a: {url}")
    
    try:
        #hHacemos una peticion POST con autenticacion Basica para obtener el token
        #verify=False le dice a request que ignore los errores de certificado.
        response=requests.post(url, auth=(username, password), verify=False) #Auth basica "username:password" encode Base64
        response.raise_for_status()#Verificamos si hubo errores HTTP.
        
        
        #--- Inspeccionamos la respuesta
        print(f"\n[+] Peticion exitosa. Satus code: {response.status_code}({response.reason})")
        
        
        print("\n[+] Cabeceras de la respuestas (Headers):")
        for key, value in response.headers.items():
            print(f"{key}:{value}")
            
        print("\n[+] Cuerpo de la respuesta (Body) en formato JSON:")
        #Usamos json.dumps para imrpmir el diccionario en forma legible
        print(json.dumps(response.json(), indent=2)) #La funcion json.dumps convierte un objeto python en un objeto json.
        #-----------------------------------
        
        

        print("Token catalyst center obtenido exitosamente.")
        return response.json().get("Token")  #response.json() parsea una cadena de texto json y la conbierte en un diccionario o lista de python.
    
    except requests.exceptions.RequestException as err:
        print(f"Error obteniendo el token de catalyst Center:{err}")
        return None



#Obtenemos una lista de dispositivos de red usando el token de autenticación
def get_catalyst_devices(base_url, token):
    url=f"{base_url}/dna/intent/api/v1/network-device"
    headers= {"X-Auth-Token":token}
    try:
        response = requests.get(url, headers=headers, verify=False)
        response.raise_for_status()
        
        print("Lista de dispositivos de Catalyst Center obtenida.")
        return response.json().get("response")
    
    except requests.exceptions.RequestException as err:
        print(f"Error obteniendo dispositivos de Catalyst Center: {err}")
        return None
    