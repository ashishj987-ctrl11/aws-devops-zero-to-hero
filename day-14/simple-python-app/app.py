import os
import socket
import datetime
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

# Configuration via environment variables (12-Factor App principle)
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "Production")

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cloud Deployment Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #0f172a; color: #f8fafc; padding: 40px; }
        .card { background: #1e293b; border-radius: 8px; padding: 24px; max-width: 600px; margin: auto; box-shadow: 0 4px 6px rgba(0,0,0,0.3); }
        h1 { color: #38bdf8; margin-top: 0; }
        .badge { background: #10b981; color: #064e3b; padding: 4px 10px; border-radius: 12px; font-weight: bold; font-size: 0.85em; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        td { padding: 10px; border-bottom: 1px solid #334155; }
        td.label { font-weight: bold; color: #94a3b8; }
    </style>
</head>
<body>
    <div class="card">
        <h1>AWS CI/CD Deployment Live <span class="badge">HEALTHY</span></h1>
        <p>Automated container deployment via AWS CodePipeline, CodeBuild & CodeDeploy.</p>
        <table>
            <tr><td class="label">Application Version</td><td>{{ version }}</td></tr>
            <tr><td class="label">Environment</td><td>{{ env }}</td></tr>
            <tr><td class="label">Container Hostname</td><td>{{ hostname }}</td></tr>
            <tr><td class="label">Server UTC Time</td><td>{{ timestamp }}</td></tr>
        </table>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        DASHBOARD_HTML,
        version=APP_VERSION,
        env=ENVIRONMENT,
        hostname=socket.gethostname(),
        timestamp=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    )

@app.route("/health")
def health_check():
    """Endpoint for AWS Load Balancers or monitoring tools to verify container health."""
    return jsonify({
        "status": "healthy",
        "version": APP_VERSION,
        "hostname": socket.gethostname()
    }), 200

@app.route("/api/info")
def system_info():
    """Metadata endpoint demonstrating REST API capabilities."""
    return jsonify({
        "service": "aws-cicd-telemetry-app",
        "environment": ENVIRONMENT,
        "version": APP_VERSION,
        "python_runtime": os.sys.version.split()[0]
    }), 200

if __name__ == "__main__":
    # Bind to 0.0.0.0 so the app is accessible outside the Docker container
    app.run(host="0.0.0.0", port=5000)
