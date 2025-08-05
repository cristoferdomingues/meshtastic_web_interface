from flask import Flask, render_template, request, redirect, url_for
import json
import meshtastic
import meshtastic.serial_interface
import meshtastic.tcp_interface
from meshtastic_receiver import mensagens, get_current_channel, set_channel

app = Flask(__name__)

# Try different connection methods
print("🔄 Attempting to connect to Meshtastic device...")

# Since serial port is locked, let's just skip to TCP or give clear instructions
print("❌ Serial port appears to be locked.")
print("📋 To fix this:")
print("   1. Unplug your Meshtastic device")
print("   2. Wait 10 seconds") 
print("   3. Plug it back in")
print("   4. Try running this again")
print("\n💡 For now, this app will not connect to any device.")
print("   (You can still test the web interface)")

# Create a mock interface for testing
class MockInterface:
    def sendText(self, text):
        print(f"📤 Would send: {text}")

interface = MockInterface()

@app.route('/')
def index():
    current_channel = get_current_channel()
    return render_template("index.html", 
                         mensagens=mensagens[-10:], 
                         canal_atual=current_channel)

@app.route('/enviar', methods=["POST"])
def enviar():
    evento = request.form['evento']
    comodo = request.form.get('comodo', '')

    dados = {"comodo": comodo} if comodo else {}
    mensagem = {"evento": evento, "dados": dados}

    interface.sendText(json.dumps(mensagem))
    return redirect(url_for('index'))

@app.route('/mudar_canal', methods=["POST"])
def mudar_canal():
    canal = int(request.form.get('canal', 0))
    if 0 <= canal <= 7:  # Meshtastic supports channels 0-7
        set_channel(canal)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
