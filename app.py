from flask import Flask, request, jsonify
import random
import datetime

app = Flask(__name__)

@app.route('/')
def playground():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Playground - abrathor.com</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 2rem;
                color: white;
            }
            .container {
                max-width: 1200px;
                margin: 0 auto;
            }
            header {
                text-align: center;
                margin-bottom: 3rem;
            }
            h1 {
                font-size: 3rem;
                margin-bottom: 0.5rem;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
                animation: fadeIn 1s ease-in;
            }
            .subtitle {
                font-size: 1.2rem;
                opacity: 0.9;
                margin-bottom: 2rem;
            }
            .playground-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 2rem;
                margin-top: 2rem;
            }
            .card {
                background: rgba(255, 255, 255, 0.1);
                backdrop-filter: blur(10px);
                border-radius: 15px;
                padding: 2rem;
                box-shadow: 0 8px 32px rgba(0,0,0,0.1);
                border: 1px solid rgba(255,255,255,0.2);
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            }
            .card:hover {
                transform: translateY(-5px);
                box-shadow: 0 12px 40px rgba(0,0,0,0.2);
            }
            .card h2 {
                font-size: 1.5rem;
                margin-bottom: 1rem;
                color: #ffd700;
            }
            button {
                background: linear-gradient(135deg, #ff6b6b, #ee5a6f);
                color: white;
                border: none;
                padding: 0.75rem 1.5rem;
                border-radius: 8px;
                font-size: 1rem;
                cursor: pointer;
                transition: all 0.3s ease;
                margin: 0.5rem 0.5rem 0.5rem 0;
            }
            button:hover {
                transform: scale(1.05);
                box-shadow: 0 4px 15px rgba(255,107,107,0.4);
            }
            input {
                padding: 0.75rem;
                border-radius: 8px;
                border: 2px solid rgba(255,255,255,0.3);
                background: rgba(255,255,255,0.1);
                color: white;
                font-size: 1rem;
                width: 100%;
                margin: 0.5rem 0;
            }
            input::placeholder {
                color: rgba(255,255,255,0.6);
            }
            .result {
                margin-top: 1rem;
                padding: 1rem;
                background: rgba(0,0,0,0.2);
                border-radius: 8px;
                min-height: 50px;
                word-wrap: break-word;
            }
            .color-box {
                width: 100%;
                height: 100px;
                border-radius: 8px;
                margin: 1rem 0;
                border: 2px solid rgba(255,255,255,0.3);
            }
            .counter-display {
                font-size: 3rem;
                font-weight: bold;
                text-align: center;
                margin: 1rem 0;
                color: #ffd700;
            }
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(-20px); }
                to { opacity: 1; transform: translateY(0); }
            }
            .time-display {
                font-size: 2rem;
                text-align: center;
                margin: 1rem 0;
                font-family: 'Courier New', monospace;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <h1>🎮 Playground</h1>
                <p class="subtitle">Welcome to abrathor.com - Your Interactive Playground</p>
            </header>

            <div class="playground-grid">
                <!-- Color Generator -->
                <div class="card">
                    <h2>🎨 Color Generator</h2>
                    <button onclick="generateColor()">Generate Random Color</button>
                    <div class="color-box" id="colorBox"></div>
                    <div class="result" id="colorResult"></div>
                </div>

                <!-- Counter -->
                <div class="card">
                    <h2>🔢 Counter</h2>
                    <div class="counter-display" id="counter">0</div>
                    <button onclick="increment()">+1</button>
                    <button onclick="decrement()">-1</button>
                    <button onclick="resetCounter()">Reset</button>
                </div>

                <!-- Text Reverser -->
                <div class="card">
                    <h2>🔄 Text Reverser</h2>
                    <input type="text" id="textInput" placeholder="Type something...">
                    <button onclick="reverseText()">Reverse It!</button>
                    <div class="result" id="reverseResult"></div>
                </div>

                <!-- Random Number -->
                <div class="card">
                    <h2>🎲 Random Number</h2>
                    <input type="number" id="maxNumber" placeholder="Max number" value="100">
                    <button onclick="generateRandom()">Generate</button>
                    <div class="result" id="randomResult"></div>
                </div>

                <!-- Live Clock -->
                <div class="card">
                    <h2>⏰ Live Clock</h2>
                    <div class="time-display" id="clock"></div>
                    <button onclick="toggleClock()" id="clockBtn">Stop</button>
                </div>

                <!-- Word Counter -->
                <div class="card">
                    <h2>📝 Word Counter</h2>
                    <textarea id="wordInput" placeholder="Type your text here..." style="width: 100%; min-height: 100px; padding: 0.75rem; border-radius: 8px; border: 2px solid rgba(255,255,255,0.3); background: rgba(255,255,255,0.1); color: white; font-size: 1rem; margin: 0.5rem 0; resize: vertical;"></textarea>
                    <button onclick="countWords()">Count Words</button>
                    <div class="result" id="wordResult"></div>
                </div>
            </div>
        </div>

        <script>
            // Color Generator
            function generateColor() {
                const colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#F7DC6F', '#BB8FCE', '#85C1E2'];
                const randomColor = colors[Math.floor(Math.random() * colors.length)];
                document.getElementById('colorBox').style.backgroundColor = randomColor;
                document.getElementById('colorResult').textContent = 'Color: ' + randomColor;
            }

            // Counter
            let counter = 0;
            function increment() {
                counter++;
                document.getElementById('counter').textContent = counter;
            }
            function decrement() {
                counter--;
                document.getElementById('counter').textContent = counter;
            }
            function resetCounter() {
                counter = 0;
                document.getElementById('counter').textContent = counter;
            }

            // Text Reverser
            function reverseText() {
                const text = document.getElementById('textInput').value;
                const reversed = text.split('').reverse().join('');
                document.getElementById('reverseResult').textContent = reversed || 'Type something first!';
            }

            // Random Number
            function generateRandom() {
                const max = parseInt(document.getElementById('maxNumber').value) || 100;
                const random = Math.floor(Math.random() * max) + 1;
                document.getElementById('randomResult').textContent = 'Random number: ' + random + ' (1-' + max + ')';
            }

            // Live Clock
            let clockRunning = true;
            function updateClock() {
                if (clockRunning) {
                    const now = new Date();
                    const time = now.toLocaleTimeString();
                    document.getElementById('clock').textContent = time;
                }
            }
            function toggleClock() {
                clockRunning = !clockRunning;
                document.getElementById('clockBtn').textContent = clockRunning ? 'Stop' : 'Start';
                if (clockRunning) {
                    updateClock();
                }
            }
            setInterval(updateClock, 1000);
            updateClock();

            // Word Counter
            function countWords() {
                const text = document.getElementById('wordInput').value;
                const words = text.trim().split(/\\s+/).filter(word => word.length > 0);
                const chars = text.length;
                const charsNoSpaces = text.replace(/\\s/g, '').length;
                document.getElementById('wordResult').innerHTML = 
                    'Words: ' + words.length + '<br>' +
                    'Characters: ' + chars + '<br>' +
                    'Characters (no spaces): ' + charsNoSpaces;
            }

            // Enter key support
            document.getElementById('textInput').addEventListener('keypress', function(e) {
                if (e.key === 'Enter') reverseText();
            });
            document.getElementById('maxNumber').addEventListener('keypress', function(e) {
                if (e.key === 'Enter') generateRandom();
            });
        </script>
    </body>
    </html>
    '''

@app.route('/api/random')
def random_api():
    max_num = request.args.get('max', 100, type=int)
    return jsonify({
        'random': random.randint(1, max_num),
        'max': max_num
    })

@app.route('/api/time')
def time_api():
    return jsonify({
        'time': datetime.datetime.now().isoformat(),
        'timestamp': datetime.datetime.now().timestamp()
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
