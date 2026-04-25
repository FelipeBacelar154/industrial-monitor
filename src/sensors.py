"""
sensors.py
----------
Responsável por simular as leituras dos sensores industriais.
Em um ambiente real, aqui você conectaria com sensores físicos
via protocolos como Modbus, OPC-UA ou MQTT.

Como funciona:
1. Gera valores aleatórios dentro de uma faixa realista
2. Adiciona variações graduais para simular comportamento real
3. Ocasionalmente gera valores fora do limite para testar alertas
"""

import random
from config import SENSORS

# Estado atual de cada sensor (para simular variações graduais)
current_values = {
    "temperatura": 45.0,
    "tensao": 225.0,
    "corrente": 25.0,
    "pressao": 5.0
}

def get_sensor_reading(sensor_id):
    """
    Simula a leitura de um sensor industrial.
    
    Parâmetros:
        sensor_id: identificador do sensor (ex: temperatura)
    
    Retorna:
        Dicionário com valor, unidade e status da leitura
    """
    if sensor_id not in SENSORS:
        return None

    sensor = SENSORS[sensor_id]

    # Variação gradual para simular sensor real
    variation = random.uniform(-2, 2)
    current_values[sensor_id] += variation

    # Ocasionalmente gera valor fora do limite (10% de chance)
    if random.random() < 0.1:
        if random.random() < 0.5:
            current_values[sensor_id] = sensor["max"] + random.uniform(1, 10)
        else:
            current_values[sensor_id] = sensor["min"] - random.uniform(1, 10)

    value = round(current_values[sensor_id], 2)

    # Determina o status
    if value < sensor["min"] or value > sensor["max"]:
        status = "alerta"
    else:
        status = "normal"

    return {
        "id": sensor_id,
        "name": sensor["name"],
        "value": value,
        "unit": sensor["unit"],
        "min": sensor["min"],
        "max": sensor["max"],
        "color": sensor["color"],
        "status": status
    }

def get_all_readings():
    """Retorna as leituras de todos os sensores."""
    readings = {}
    for sensor_id in SENSORS:
        readings[sensor_id] = get_sensor_reading(sensor_id)
    return readings