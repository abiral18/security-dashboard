from flask import Flask, jsonify, render_template
import psutil
import socket
import threading

app = Flask(__name__)

def scan_port(host, port, open_ports):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((host, port))
        sock.close()
        if result == 0:
            open_ports.append(port)
    except:
        pass

def get_open_ports():
    open_ports = []
    threads = []
    for port in range(1, 1025):
        t = threading.Thread(target=scan_port, args=('127.0.0.1', port, open_ports))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return sorted(open_ports)

@app.route('/api/ports')
def ports():
    return jsonify(get_open_ports())

@app.route('/api/processes')
def processes():
    procs = []
    for p in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            procs.append(p.info)
        except:
            pass
    return jsonify(sorted(procs, key=lambda x: x['cpu_percent'], reverse=True)[:15])

@app.route('/api/system')
def system():
    return jsonify({
        'cpu': psutil.cpu_percent(interval=1),
        'memory': psutil.virtual_memory().percent,
        'disk': psutil.disk_usage('/').percent
    })

@app.route('/')
def dashboard():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)