from flask import Flask, jsonify
import requests
import pymysql

app = Flask(__name__)

DB_HOST = "terraform-20260219185045927000000002.cgtethmrt6kl.us-east-1.rds.amazonaws.com"
NEXT_MICRO = "http://lb-micro1-1426344208.us-east-1.elb.amazonaws.com"
@app.route('/')
def home():
    db_status = "OK"
    try:
        conn = pymysql.connect(host=DB_HOST, user='admin', password='admin12345', connect_timeout=3)
        conn.close()
    except: db_status = "Error de Conexión"
    
    try: res = requests.get(NEXT_MICRO, timeout=3); next_m = "Conectado"
    except: next_m = "Offline"

    return jsonify({"micro": "Security (1)", "db": db_status, "next_micro": next_m})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)