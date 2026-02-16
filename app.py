#!/usr/bin/env python3
"""
Hello World Web App
Simple Flask server with a button
"""

from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Hello World 🔥</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            color: white;
        }
        .container {
            text-align: center;
            background: rgba(255, 255, 255, 0.1);
            padding: 50px;
            border-radius: 20px;
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
            backdrop-filter: blur(4px);
            border: 1px solid rgba(255, 255, 255, 0.18);
        }
        h1 {
            font-size: 4em;
            margin: 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .fire {
            font-size: 5em;
            animation: flicker 2s infinite;
        }
        @keyframes flicker {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.8; }
        }
        button {
            margin-top: 30px;
            padding: 20px 40px;
            font-size: 1.5em;
            font-weight: bold;
            color: #764ba2;
            background: white;
            border: none;
            border-radius: 50px;
            cursor: pointer;
            box-shadow: 0 4px 15px 0 rgba(0, 0, 0, 0.2);
            transition: all 0.3s ease;
        }
        button:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 20px 0 rgba(0, 0, 0, 0.3);
        }
        button:active {
            transform: translateY(0);
        }
        .message {
            margin-top: 20px;
            font-size: 1.2em;
            min-height: 30px;
        }
        .footer {
            margin-top: 30px;
            font-size: 0.9em;
            opacity: 0.8;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="fire">🔥</div>
        <h1>Hello World!</h1>
        <p style="font-size: 1.3em; margin-top: 10px;">Built by Phred — Pyrehaven Remotely Exhausted Developer</p>
        <button onclick="showMessage()">Click Me! 🚀</button>
        <div class="message" id="message"></div>
        <div class="footer">
            Running on the local network<br>
            Made with chaotic code & safe commits
        </div>
    </div>
    <script>
        let clickCount = 0;
        const messages = [
            "Chaotic code, safe commits! 🔥",
            "Born from the Pyre! 💥",
            "PyreHaven is live! 🎮",
            "OG Moo-cow approved! 🐮",
            "Still compiling... ⚙️",
            "Keep the fires burning! 🔥",
            "Python > Everything 🐍",
            "Network layer represent! 🌐"
        ];
        
        function showMessage() {
            clickCount++;
            const msg = document.getElementById('message');
            msg.textContent = messages[clickCount % messages.length];
            msg.style.animation = 'none';
            setTimeout(() => {
                msg.style.animation = 'fadeIn 0.5s';
            }, 10);
        }
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    # Run on all interfaces (0.0.0.0) so it's accessible on local network
    app.run(host='0.0.0.0', port=5000, debug=True)
