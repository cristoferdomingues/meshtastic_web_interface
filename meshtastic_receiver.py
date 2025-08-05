import meshtastic
import meshtastic.serial_interface
from pubsub import pub
import threading
import json

mensagens = []

# Configure the channel to listen to (0 = primary channel, 1-7 = secondary channels)
CHANNEL_TO_LISTEN = 1  # Change this to the channel number you want

def set_channel(channel_number):
    """Change the channel to listen to"""
    global CHANNEL_TO_LISTEN
    CHANNEL_TO_LISTEN = channel_number
    print(f"📡 Now listening to channel: {channel_number}")

def get_current_channel():
    """Get the current channel being monitored"""
    return CHANNEL_TO_LISTEN

def on_receive(packet):
    try:
        # Check if packet has the required structure
        if not isinstance(packet, dict):
            return
            
        # Filter by channel if specified
        packet_channel = packet.get('channel', 0)
        if packet_channel != CHANNEL_TO_LISTEN:
            return
            
        # Check if packet has decoded content
        decoded = packet.get('decoded')
        if not decoded:
            return
            
        payload = decoded.get('payload')
        if not payload:
            return
            
        # Handle different payload types
        if isinstance(payload, dict) and 'text' in payload:
            texto = payload['text']
        elif hasattr(payload, 'decode'):
            texto = payload.decode('utf-8')
        else:
            texto = str(payload)
            
        print(f"📨 Raw message on channel {packet_channel}: {texto}")
        
        # Try to parse as JSON, but don't fail if it's not JSON
        try:
            data = json.loads(texto)
            mensagens.append(data)
            print(f"📨 Parsed JSON: {data}")
        except json.JSONDecodeError:
            # If not JSON, store as plain text
            text_message = {"texto": texto, "canal": packet_channel}
            mensagens.append(text_message)
            print(f"📨 Plain text message: {text_message}")
            
    except Exception as e:
        print(f"Erro ao processar mensagem: {e}")
        print(f"Packet structure: {type(packet)} - {packet}")

def iniciar_interface():
    try:
        print("🔄 Receiver: Attempting to connect...")
        interface = meshtastic.serial_interface.SerialInterface()
        pub.subscribe(on_receive, "meshtastic.receive")
        print("✅ Receiver: Connected successfully")
    except Exception as e:
        print(f"⚠️  Receiver: Could not connect ({e})")
        print("💡 Receiver: Skipping background connection")

# Only start if not in a locked state
try:
    threading.Thread(target=iniciar_interface, daemon=True).start()
except:
    print("⚠️  Background receiver disabled due to connection issues")
