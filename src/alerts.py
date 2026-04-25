"""
alerts.py
---------
Responsável por gerenciar os alertas do sistema de monitoramento.
Quando um sensor ultrapassa os limites definidos, um alerta é gerado
e registrado no histórico.

Como funciona:
1. Recebe a leitura do sensor
2. Verifica se está fora dos limites
3. Gera uma mensagem de alerta clara
4. Mantém um histórico dos últimos alertas
"""

from datetime import datetime

# Histórico dos últimos alertas (máximo 50)
alert_history = []

def check_alert(reading):
    """
    Verifica se uma leitura gerou alerta e registra no histórico.
    
    Parâmetros:
        reading: dicionário com dados da leitura do sensor
    
    Retorna:
        alert: dicionário com dados do alerta ou None
    """
    if reading["status"] != "alerta":
        return None

    value = reading["value"]
    name = reading["name"]
    unit = reading["unit"]

    # Define a mensagem do alerta
    if value > reading["max"]:
        message = f"⚠️ {name} ACIMA do limite! Valor: {value}{unit} (máx: {reading['max']}{unit})"
        level = "high"
    else:
        message = f"⚠️ {name} ABAIXO do limite! Valor: {value}{unit} (mín: {reading['min']}{unit})"
        level = "low"

    alert = {
        "sensor": reading["id"],
        "name": name,
        "message": message,
        "value": value,
        "unit": unit,
        "level": level,
        "timestamp": datetime.now().strftime("%H:%M:%S")
    }

    # Adiciona ao histórico e mantém apenas os últimos 50
    alert_history.insert(0, alert)
    if len(alert_history) > 50:
        alert_history.pop()

    return alert

def get_alert_history():
    """Retorna o histórico de alertas."""
    return alert_history