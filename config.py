"""
config.py
---------
Configurações gerais do sistema de monitoramento industrial.
Define os limites de alerta para cada sensor e configurações do servidor.

Como funciona:
- Cada sensor tem um valor mínimo e máximo permitido
- Se o valor sair desse intervalo, um alerta é disparado
"""

# Configurações do servidor
HOST = "0.0.0.0"
PORT = 5000
DEBUG = True

# Intervalo de atualização dos sensores (em segundos)
UPDATE_INTERVAL = 2

# Configurações dos sensores e seus limites de alerta
SENSORS = {
    "temperatura": {
        "name": "Temperatura",
        "unit": "°C",
        "min": 10,
        "max": 80,
        "color": "#ef4444"
    },
    "tensao": {
        "name": "Tensão",
        "unit": "V",
        "min": 210,
        "max": 240,
        "color": "#f59e0b"
    },
    "corrente": {
        "name": "Corrente",
        "unit": "A",
        "min": 0,
        "max": 50,
        "color": "#6366f1"
    },
    "pressao": {
        "name": "Pressão",
        "unit": "bar",
        "min": 1,
        "max": 10,
        "color": "#22c55e"
    }
}

# Banco de dados
DATABASE = "monitor.db"