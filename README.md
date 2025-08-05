# Meshtastic Web Interface 📡

A Flask-based web interface for interacting with Meshtastic devices through a browser. This application allows you to send commands, monitor messages, and manage channel configurations for your Meshtastic network.

## Features

- 🌐 **Web-based Interface**: Control your Meshtastic device through a clean, intuitive web interface
- 📡 **Multi-channel Support**: Switch between Meshtastic channels (0-7) with real-time monitoring
- 📤 **Command Sending**: Send predefined events and custom commands to your mesh network
- 📨 **Message Monitoring**: Real-time display of received messages from the active channel
- 🔄 **Auto-reconnection**: Handles device connection issues gracefully with fallback modes
- 🇧🇷 **Portuguese Interface**: User interface in Portuguese (easily customizable)

## Prerequisites

- Python 3.9+
- Meshtastic device (connected via USB or TCP)
- Flask and Meshtastic Python library

## Installation

1. **Clone or download the project**
   ```bash
   cd meshtastic_web_interface
   ```

2. **Set up virtual environment** (recommended)
   ```bash
   python -m venv meshtastic-env
   source meshtastic-env/bin/activate  # On Windows: meshtastic-env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install flask meshtastic pypubsub
   ```

## Usage

### Starting the Application

1. **Connect your Meshtastic device** via USB
2. **Run the Flask application**:
   ```bash
   python app.py
   ```
3. **Open your browser** and navigate to: `http://localhost:5000`

### Device Connection

The application attempts to connect to your Meshtastic device automatically. If the serial port is locked or unavailable:

1. Unplug your Meshtastic device
2. Wait 10 seconds
3. Plug it back in
4. Restart the application

**Note**: The app includes a mock mode for testing the interface without a connected device.

### Interface Overview

#### Channel Management
- **Current Channel Display**: Shows which channel (0-7) is currently active
- **Channel Switching**: Use the dropdown to change the monitoring channel
- Channel 0 is the primary channel, channels 1-7 are secondary

#### Sending Commands
The interface provides predefined commands:
- **Porta Aberta** (Door Open)
- **Ligar Luz** (Turn On Light) 
- **Alerta** (Alert)

You can also specify an optional room/location (`Cômodo`) for context.

#### Message Monitoring
- Displays the last 10 messages from the active channel
- Shows both JSON-formatted commands and plain text messages
- Real-time updates as new messages are received

## Project Structure

```
meshtastic_web_interface/
├── app.py                     # Main Flask application
├── meshtastic_receiver.py     # Background message receiver
├── templates/
│   └── index.html            # Web interface template
└── README.md                 # This file
```

### Key Components

#### `app.py`
- Main Flask application with routes for the web interface
- Handles message sending and channel management
- Includes fallback mock interface for testing

#### `meshtastic_receiver.py`
- Background service that listens for incoming Meshtastic messages
- Filters messages by channel
- Handles both JSON and plain text message formats
- Maintains message history

#### `templates/index.html`
- Clean, responsive web interface
- Real-time display of messages and system status
- Form-based command sending interface

## Configuration

### Channel Configuration
By default, the receiver listens to channel 1. You can change this by:
1. Using the web interface dropdown
2. Modifying the `CHANNEL_TO_LISTEN` variable in `meshtastic_receiver.py`

### Custom Commands
To add new command types, modify the `<select>` options in `templates/index.html`:

```html
<option value="your_command">Your Command Name</option>
```

## API Endpoints

- **GET /** - Main interface page
- **POST /enviar** - Send a command to the mesh network
- **POST /mudar_canal** - Change the active channel

## Message Format

Commands are sent as JSON objects:
```json
{
  "evento": "command_name",
  "dados": {
    "comodo": "optional_room_name"
  }
}
```

## Troubleshooting

### Common Issues

1. **Serial Port Locked**
   - Disconnect and reconnect the Meshtastic device
   - Ensure no other applications are using the serial port
   - Check device permissions on Linux/macOS

2. **No Messages Received**
   - Verify the correct channel is selected
   - Check that other devices are transmitting on the same channel
   - Ensure the Meshtastic device is properly configured

3. **Connection Failed**
   - The app will run in mock mode for interface testing
   - Check USB cable and device connection
   - Try restarting both the device and application

### Debug Mode

The application runs in debug mode by default. Check the console output for detailed connection and message information.

## Dependencies

- **Flask**: Web framework
- **meshtastic**: Official Meshtastic Python library
- **pypubsub**: For message handling

## Contributing

Feel free to contribute by:
- Adding new command types
- Improving the user interface
- Adding support for additional Meshtastic features
- Translating the interface to other languages

## License

This project is open source. Please refer to the main project license for details.

---

**Note**: This interface is designed for local network use. For production deployments, consider adding authentication and HTTPS support.