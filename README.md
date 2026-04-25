# Industrial Monitor

A real-time industrial monitoring dashboard built with Python, Flask, WebSocket and Plotly.
Simulates industrial sensors (temperature, voltage, current and pressure) with live charts and automatic alerts.

## 🚀 Features

- Real-time sensor monitoring via WebSocket
- Live charts with historical data
- Automatic alerts when values exceed limits
- Data saved to SQLite database
- Responsive dark dashboard

## 🛠 Technologies

- Python 3.x
- Flask
- Flask-SocketIO
- Plotly.js
- SQLite3
- HTML5 / CSS3

## 📊 Monitored Sensors

| Sensor | Unit | Min | Max |
|--------|------|-----|-----|
| Temperature | °C | 10 | 80 |
| Voltage | V | 210 | 240 |
| Current | A | 0 | 50 |
| Pressure | bar | 1 | 10 |

## 📁 Project Structure

    industrial-monitor/
    ├── src/
    │   ├── database.py
    │   ├── sensors.py
    │   └── alerts.py
    ├── templates/
    │   └── index.html
    ├── static/
    │   └── style.css
    ├── main.py
    └── config.py

## ⚙️ How to use

### Installation

    git clone https://github.com/FelipeBacelar154/industrial-monitor.git
    cd industrial-monitor
    pip install flask flask-socketio plotly pandas

### Running

    python main.py

Open http://localhost:5000 in your browser.

## 💡 Use Case

This project simulates an industrial monitoring system similar to what is used in companies like ArcelorMittal, Vale and Petrobras to monitor equipment in real time.

In a real environment, the sensors.py file would connect to physical sensors via protocols like Modbus, OPC-UA or MQTT.

## 👨‍💻 Author

Felipe Bacelar - [GitHub](https://github.com/FelipeBacelar154)