from cryptography.fernet import Fernet
import json

chave = Fernet(b'CHAVE_FERNET_REMOVIDA')

infos = json.dumps({"web":{"client_id":"CLIENT_ID_REMOVIDO.apps.googleusercontent.com","project_id":"PROJECT_ID_REMOVIDO","auth_uri":"https://accounts.google.com/o/oauth2/auth","token_uri":"https://oauth2.googleapis.com/token","auth_provider_x509_cert_url":"https://www.googleapis.com/oauth2/v1/certs","client_secret":"CLIENT_SECRET_REMOVIDO","redirect_uris":["https://developers.google.com/oauthplayground","http://127.0.0.1:8080/"]}}).encode()


with open('../config/data.dll', 'w', encoding='utf-8') as file:
    file.write(chave.encrypt(infos).decode('utf-8'))