"""
main.py
-------
Ponto de entrada do sistema de monitoramento industrial.
Inicializa o servidor Flask com WebSocket para comunicação
em tempo real com o dashboard.

Como funciona:
1. Inicia o banco de dados
2. Sobe o servidor Flask
3. A cada 2 segundos envia leituras dos sensores para o dashboard
4. O dashboard atualiza os gráficos em tempo real

Como usar:
1. Execute: python main.py
2. Acesse: http://localhost:5000
"""

from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import threading
import time

from config import HOST, PORT, DEBUG, UPDATE_INTERVAL
from src.database import create_tables, save_reading
from src.sensors import get_all_readings
from src.alerts import check_alert, get_alert_history

app = Flask(__name__, static_folder='static', template_folder='templates')
app.config["SECRET_KEY"] = "industrial-monitor-secret"
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route("/")
def index():
    """Rota principal — retorna o dashboard."""
    return render_template("index.html")

@app.route("/history")
def history():
    """Rota para buscar histórico de alertas."""
    return {"alerts": get_alert_history()}

def send_readings():
    """
    Função que roda em background e envia leituras
    dos sensores para o dashboard via WebSocket.
    """
    while True:
        readings = get_all_readings()
        alerts = []

        for sensor_id, reading in readings.items():
            # Salva no banco de dados
            save_reading(
                sensor=sensor_id,
                value=reading["value"],
                unit=reading["unit"],
                status=reading["status"]
            )

            # Verifica alertas
            alert = check_alert(reading)
            if alert:
                alerts.append(alert)

        # Envia para o dashboard
        socketio.emit("readings", {
            "readings": readings,
            "alerts": alerts
        })

        time.sleep(UPDATE_INTERVAL)

if __name__ == "__main__":
    print("=" * 50)
    print("   INDUSTRIAL MONITOR")
    print("=" * 50)

    # Inicializa o banco de dados
    create_tables()

    # Inicia o envio de leituras em background
    thread = threading.Thread(target=send_readings)
    thread.daemon = True
    thread.start()

    print(f"\n🚀 Servidor iniciado em http://localhost:{PORT}")
    print("=" * 50)

    socketio.run(app, host=HOST, port=PORT, debug=DEBUG)