from flask import Flask, jsonify, render_template_string
import psutil
import socket
import platform
import time

app = Flask(__name__)
boot_time = psutil.boot_time()

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>System Monitor Dashboard</title>
    <style>
        body {
            font-family: Arial;
            background: linear-gradient(135deg, #141E30, #243B55);
            color: white;
            height: 100vh;
            margin: 0;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .card {
            background: rgba(0,0,0,0.4);
            padding: 30px;
            border-radius: 20px;
            width: 420px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.5);
        }
        h1 {
            text-align: center;
            margin-bottom: 20px;
        }
        .item {
            margin: 12px 0;
        }
        .label {
            margin-bottom: 5px;
        }
        .bar {
            background: #333;
            border-radius: 20px;
            overflow: hidden;
            height: 22px;
        }
        .fill {
            height: 100%;
            line-height: 22px;
            padding-right: 10px;
            text-align: right;
            font-weight: bold;
        }
        .green { background: #2ecc71; }
        .yellow { background: #f1c40f; }
        .red { background: #e74c3c; }
        .info {
            font-size: 14px;
            opacity: 0.9;
            margin-top: 10px;
        }
    </style>
</head>
<body>

<div class="card">
    <h1>📊 System Dashboard</h1>

    <div class="item">
        <div class="label">CPU Usage</div>
        <div class="bar"><div id="cpu" class="fill">0%</div></div>
    </div>

    <div class="item">
        <div class="label">RAM Usage</div>
        <div class="bar"><div id="ram" class="fill">0%</div></div>
    </div>

    <div class="item">
        <div class="label">Disk Usage</div>
        <div class="bar"><div id="disk" class="fill">0%</div></div>
    </div>

    <div class="info" id="info"></div>
</div>

<script>
function colorClass(value) {
    if (value < 50) return "green";
    if (value < 75) return "yellow";
    return "red";
}

function update() {
    fetch("/stats")
    .then(res => res.json())
    .then(data => {
        ["cpu","ram","disk"].forEach(k => {
            let el = document.getElementById(k);
            el.style.width = data[k] + "%";
            el.innerHTML = data[k] + "%";
            el.className = "fill " + colorClass(data[k]);
        });

        document.getElementById("info").innerHTML =
            "🖥 Host: " + data.host +
            "<br>⚙ OS: " + data.os +
            "<br>⏱ Uptime: " + data.uptime +
            "<br>🧠 CPU Cores: " + data.cores +
            "<br>📈 Load Avg: " + data.load;
    });
}

setInterval(update, 1000);
update();
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/stats")
def stats():
    uptime_seconds = int(time.time() - boot_time)
    uptime = f"{uptime_seconds//3600}h {(uptime_seconds%3600)//60}m"

    return jsonify({
        "cpu": psutil.cpu_percent(interval=0.2),
        "ram": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent,
        "host": socket.gethostname(),
        "os": platform.system(),
        "cores": psutil.cpu_count(),
        "load": psutil.getloadavg()[0],
        "uptime": uptime
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
