from flask import Flask, jsonify, render_template_string
import psutil

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>System Monitor</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #1d2671, #c33764);
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            color: white;
        }
        .card {
            background: rgba(0,0,0,0.35);
            padding: 40px;
            border-radius: 20px;
            width: 350px;
            text-align: center;
            box-shadow: 0 15px 30px rgba(0,0,0,0.4);
        }
        h1 {
            margin-bottom: 25px;
        }
        .meter {
            margin: 20px 0;
        }
        .label {
            font-size: 18px;
            margin-bottom: 8px;
        }
        .bar {
            background: #333;
            border-radius: 20px;
            overflow: hidden;
            height: 22px;
        }
        .fill {
            height: 100%;
            text-align: right;
            padding-right: 10px;
            line-height: 22px;
            font-weight: bold;
        }
        .cpu {
            background: linear-gradient(90deg, #00f260, #0575e6);
        }
        .ram {
            background: linear-gradient(90deg, #f7971e, #ffd200);
        }
        .footer {
            margin-top: 20px;
            font-size: 14px;
            opacity: 0.8;
        }
    </style>
</head>
<body>

<div class="card">
    <h1>🖥️ System Usage</h1>

    <div class="meter">
        <div class="label">CPU Usage</div>
        <div class="bar">
            <div class="fill cpu" id="cpu">0%</div>
        </div>
    </div>

    <div class="meter">
        <div class="label">RAM Usage</div>
        <div class="bar">
            <div class="fill ram" id="ram">0%</div>
        </div>
    </div>

    <div class="footer">Flask • Docker • DevOps</div>
</div>

<script>
function updateStats() {
    fetch('/stats')
        .then(response => response.json())
        .then(data => {
            let cpu = document.getElementById('cpu');
            let ram = document.getElementById('ram');

            cpu.style.width = data.cpu + "%";
            cpu.innerHTML = data.cpu + "%";

            ram.style.width = data.ram + "%";
            ram.innerHTML = data.ram + "%";
        });
}

setInterval(updateStats, 1000);
updateStats();
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/stats")
def stats():
    return jsonify({
        "cpu": psutil.cpu_percent(interval=0.5),
        "ram": psutil.virtual_memory().percent
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
