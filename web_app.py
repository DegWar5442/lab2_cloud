from flask import Flask, request, jsonify
from summarizer_core import TextSummarizer, get_examples_list, get_example_by_key

app = Flask(__name__)

# HTML вбудований прямо в код
HTML_TEMPLATE = '''<!DOCTYPE html>
<html lang="uk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HuggingFace Text Summarizer</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        .header {
            text-align: center;
            color: white;
            margin-bottom: 30px;
        }
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }
        .header p {
            font-size: 1.2em;
            opacity: 0.9;
        }
        .api-key-section {
            background: white;
            border-radius: 15px;
            padding: 25px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        .api-key-section h3 {
            color: #333;
            margin-bottom: 15px;
        }
        .api-key-input {
            width: 100%;
            padding: 12px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 16px;
        }
        .help-text {
            margin-top: 10px;
            font-size: 14px;
            color: #666;
        }
        .help-text a {
            color: #667eea;
            text-decoration: none;
        }
        .main-content {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 20px;
        }
        .panel {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        .panel-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }
        .panel-header h2 {
            color: #333;
            font-size: 1.5em;
        }
        .btn {
            padding: 8px 16px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 14px;
            transition: all 0.3s;
            font-weight: 500;
        }
        .btn-primary {
            background: #667eea;
            color: white;
        }
        .btn-primary:hover {
            background: #5568d3;
        }
        .btn-secondary {
            background: #f0f0f0;
            color: #333;
        }
        textarea {
            width: 100%;
            height: 300px;
            padding: 15px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 16px;
            resize: vertical;
            font-family: inherit;
        }
        .output-area {
            width: 100%;
            height: 300px;
            padding: 15px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            background: #f8f9fa;
            overflow-y: auto;
            font-size: 16px;
            line-height: 1.6;
        }
        .output-area.empty {
            display: flex;
            align-items: center;
            justify-content: center;
            color: #999;
            font-style: italic;
        }
        .output-area.loading {
            display: flex;
            align-items: center;
            justify-content: center;
            flex-direction: column;
            gap: 15px;
        }
        .actions {
            margin-top: 15px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .char-count {
            color: #666;
            font-size: 14px;
        }
        .action-buttons {
            display: flex;
            gap: 10px;
        }
        .stats {
            background: #e8f5e9;
            border: 2px solid #4caf50;
            border-radius: 8px;
            padding: 15px;
            margin-top: 15px;
        }
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            text-align: center;
        }
        .stat-item {
            color: #2e7d32;
        }
        .stat-label {
            font-size: 12px;
            text-transform: uppercase;
            margin-bottom: 5px;
            opacity: 0.8;
        }
        .stat-value {
            font-size: 24px;
            font-weight: bold;
        }
        .error {
            background: #ffebee;
            border: 2px solid #f44336;
            border-radius: 8px;
            padding: 15px;
            margin-top: 15px;
            color: #c62828;
        }
        .spinner {
            width: 50px;
            height: 50px;
            border: 5px solid #f3f3f3;
            border-top: 5px solid #667eea;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        .examples-section {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            margin-bottom: 20px;
        }
        .examples-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 15px;
        }
        .example-card {
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            padding: 15px;
            cursor: pointer;
            transition: all 0.3s;
        }
        .example-card:hover {
            border-color: #667eea;
            background: #f8f9ff;
        }
        .example-title {
            font-weight: bold;
            color: #333;
            margin-bottom: 5px;
        }
        .example-length {
            color: #666;
            font-size: 12px;
        }
        @media (max-width: 768px) {
            .main-content {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>HuggingFace Text Summarizer</h1>
            <p>Автоматичне стискання текстів за допомогою моделі BART</p>
        </div>

        <div class="api-key-section">
            <h3>API ключ HuggingFace</h3>
            <input type="password" id="apiKey" class="api-key-input" placeholder="Введіть ваш API ключ...">
            <div class="help-text">
                Отримайте безкоштовний ключ на
                <a href="https://huggingface.co/settings/tokens" target="_blank">huggingface.co/settings/tokens</a>
            </div>
        </div>

        <div class="examples-section">
            <h3>Приклади текстів</h3>
            <div id="examplesGrid" class="examples-grid">
                <!-- Приклади будуть завантажені динамічно -->
            </div>
        </div>

        <div class="main-content">
            <div class="panel">
                <div class="panel-header">
                    <h2>Вхідний текст</h2>
                    <button class="btn btn-secondary" onclick="clearAll()">Очистити</button>
                </div>
                <textarea id="inputText" placeholder="Вставте текст для узагальнення..."></textarea>
                <div class="actions">
                    <span class="char-count">Символів: <strong id="charCount">0</strong></span>
                    <div class="action-buttons">
                        <button class="btn btn-primary" onclick="summarize()" id="summarizeBtn">Узагальнити</button>
                    </div>
                </div>
            </div>

            <div class="panel">
                <div class="panel-header">
                    <h2>Резюме</h2>
                    <button class="btn btn-secondary" onclick="copySummary()" id="copyBtn" style="display: none;">Копіювати</button>
                </div>
                <div id="outputArea" class="output-area empty">Тут з'явиться узагальнений текст...</div>
                <div id="statsArea"></div>
                <div id="errorArea"></div>
            </div>
        </div>
    </div>

    <script>
        const inputText = document.getElementById('inputText');
        const outputArea = document.getElementById('outputArea');
        const charCount = document.getElementById('charCount');
        const apiKeyInput = document.getElementById('apiKey');
        const summarizeBtn = document.getElementById('summarizeBtn');
        const copyBtn = document.getElementById('copyBtn');
        const statsArea = document.getElementById('statsArea');
        const errorArea = document.getElementById('errorArea');
        const examplesGrid = document.getElementById('examplesGrid');

        // Завантаження прикладів
        async function loadExamples() {
            try {
                const response = await fetch('/examples');
                const examples = await response.json();
                examplesGrid.innerHTML = examples.map(([key, [title, text]]) =>
                    `<div class="example-card" onclick="loadExample('${key}')">
                        <div class="example-title">${title}</div>
                        <div class="example-length">${text.length} символів</div>
                    </div>`
                ).join('');
            } catch (error) {
                console.error('Error loading examples:', error);
            }
        }

        // Підрахунок символів
        inputText.addEventListener('input', () => {
            charCount.textContent = inputText.value.length;
        });

        // Завантаження прикладу
        function loadExample(key) {
            fetch(`/examples/${key}`)
                .then(response => response.json())
                .then(data => {
                    inputText.value = data.text;
                    charCount.textContent = inputText.value.length;
                })
                .catch(error => console.error('Error loading example:', error));
        }

        // Очистка
        function clearAll() {
            inputText.value = '';
            outputArea.className = 'output-area empty';
            outputArea.textContent = 'Тут з\'явиться узагальнений текст...';
            charCount.textContent = '0';
            copyBtn.style.display = 'none';
            statsArea.innerHTML = '';
            errorArea.innerHTML = '';
        }

        // Узагальнення
        async function summarize() {
            const text = inputText.value.trim();
            const apiKey = apiKeyInput.value.trim();

            if (!text) {
                showError('Будь ласка, введіть текст для узагальнення');
                return;
            }

            if (!apiKey) {
                showError('Будь ласка, введіть API ключ HuggingFace');
                return;
            }

            outputArea.className = 'output-area loading';
            outputArea.innerHTML = '<div class="spinner"></div><p>Обробка тексту...</p>';
            summarizeBtn.disabled = true;
            statsArea.innerHTML = '';
            errorArea.innerHTML = '';
            copyBtn.style.display = 'none';

            try {
                const response = await fetch('/summarize', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ text: text, api_key: apiKey })
                });

                const data = await response.json();

                if (data.success) {
                    outputArea.className = 'output-area';
                    outputArea.textContent = data.summary;
                    copyBtn.style.display = 'block';

                    statsArea.innerHTML = `
                        <div class="stats">
                            <div class="stats-grid">
                                <div class="stat-item">
                                    <div class="stat-label">Оригінал</div>
                                    <div class="stat-value">${data.stats.original_length}</div>
                                </div>
                                <div class="stat-item">
                                    <div class="stat-label">Резюме</div>
                                    <div class="stat-value">${data.stats.summary_length}</div>
                                </div>
                                <div class="stat-item">
                                    <div class="stat-label">Стиснення</div>
                                    <div class="stat-value">${data.stats.compression}%</div>
                                </div>
                            </div>
                        </div>
                    `;
                } else {
                    showError(data.error || 'Невідома помилка');
                }
            } catch (error) {
                showError('Помилка з\'єднання з сервером: ' + error.message);
            } finally {
                summarizeBtn.disabled = false;
            }
        }

        // Копіювання
        function copySummary() {
            navigator.clipboard.writeText(outputArea.textContent).then(() => {
                const originalText = copyBtn.textContent;
                copyBtn.textContent = 'Скопійовано!';
                setTimeout(() => { copyBtn.textContent = originalText; }, 2000);
            });
        }

        // Показати помилку
        function showError(message) {
            outputArea.className = 'output-area empty';
            outputArea.textContent = 'Тут з\'явиться узагальнений текст...';
            errorArea.innerHTML = `<div class="error"><strong>Помилка:</strong> ${message}</div>`;
        }

        // Завантажити приклади при старті
        loadExamples();
    </script>
</body>
</html>'''

@app.route('/')
def index():
    return HTML_TEMPLATE

@app.route('/examples')
def get_examples():
    examples = get_examples_list()
    return jsonify(examples)

@app.route('/examples/<key>')
def get_example(key):
    text = get_example_by_key(key)
    if text:
        return jsonify({"text": text})
    return jsonify({"error": "Example not found"}), 404

@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.get_json()

    text = data.get('text', '').strip()
    api_key = data.get('api_key', '').strip()

    if not text:
        return jsonify({"success": False, "error": "Text is required"}), 400

    if not api_key:
        return jsonify({"success": False, "error": "API key is required"}), 400

    summarizer = TextSummarizer(api_key)
    result = summarizer.summarize(text, return_dict=True)

    if result["success"]:
        return jsonify({
            "success": True,
            "summary": result["summary"],
            "stats": {
                "original_length": len(text),
                "summary_length": len(result["summary"]),
                "compression": round((1 - len(result["summary"])/len(text)) * 100, 1)
            }
        })
    else:
        return jsonify({"success": False, "error": result["error"]}), 500

if __name__ == '__main__':
    print("\n" + "="*60)
    print("HuggingFace Summarizer Web App")
    print("="*60)
    print("\nВідкрийте у браузері: http://localhost:5000")
    print("Натисніть Ctrl+C для зупинки сервера\n")

    app.run(debug=True, host='0.0.0.0', port=5000)