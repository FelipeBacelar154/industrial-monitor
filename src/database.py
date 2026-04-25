"""
database.py
-----------
Responsável por criar e gerenciar o banco de dados SQLite.
Salva o histórico de todas as leituras dos sensores.

Como funciona:
1. Cria a tabela de leituras se não existir
2. Salva cada leitura com timestamp
3. Permite buscar o histórico de leituras
"""

import sqlite3
from datetime import datetime
from config import DATABASE

def get_connection():
    """Retorna uma conexão com o banco de dados."""
    return sqlite3.connect(DATABASE)

def create_tables():
    """Cria as tabelas necessárias no banco de dados."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sensor TEXT NOT NULL,
            value REAL NOT NULL,
            unit TEXT NOT NULL,
            status TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()
    print("✅ Banco de dados inicializado!")

def save_reading(sensor, value, unit, status):
    """
    Salva uma leitura do sensor no banco de dados.
    
    Parâmetros:
        sensor: nome do sensor (ex: temperatura)
        value: valor lido
        unit: unidade de medida (ex: °C)
        status: status da leitura (normal, alerta)
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO readings (sensor, value, unit, status)
        VALUES (?, ?, ?, ?)
    """, (sensor, value, unit, status))

    conn.commit()
    conn.close()

def get_history(sensor, limit=50):
    """
    Retorna o histórico de leituras de um sensor.
    
    Parâmetros:
        sensor: nome do sensor
        limit: quantidade de registros a retornar
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT value, status, timestamp
        FROM readings
        WHERE sensor = ?
        ORDER BY timestamp DESC
        LIMIT ?
    """, (sensor, limit))

    rows = cursor.fetchall()
    conn.close()

    return [{"value": r[0], "status": r[1], "timestamp": r[2]} for r in rows]