import os
import hvac

def get_vault_client():
    url = os.environ.get('VAULT_ADDR', "http://127.0.0.1:8200")
    token = os.environ.get('VAULT_TOKEN', 'hvs.Z2jxyicwGWxK3bQWok2MWJqU')

    client = hvac.Client(url=url, token=token)

    role_id = os.environ.get("VAULT_ROLE_ID")
    secret_id = os.environ.get("VAULT_SECRET_ID")

    if role_id and secret_id:
        client.auth.approle.login(role_id=role_id, secret_id=secret_id)
    if not client.is_authenticated():
        raise RuntimeError("Authentication failed")
    return client

def get_kv_secret(path):
    client = get_vault_client()
    response = client.secrets.kv.read_secret_version(path)
    data= response['data']['data']
    return data

