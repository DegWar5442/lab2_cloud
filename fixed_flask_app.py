from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Приклади текстів
EXAMPLES = {
    "1": ("Climate Change Report", """Climate change is accelerating at an unprecedented rate, according to a new report released by the United Nations Intergovernmental Panel on Climate Change. The report, which synthesizes findings from over 14,000 scientific studies, warns that global temperatures could rise by 1.5 degrees Celsius above pre-industrial levels within the next two decades. Scientists emphasize that immediate and drastic reductions in greenhouse gas emissions are necessary to avoid the most catastrophic consequences. The report highlights increased frequency of extreme weather events, rising sea levels, and threats to biodiversity as key concerns requiring urgent action from world leaders."""),
    "2": ("AI Revolution", """Artificial intelligence and machine learning are revolutionizing industries across the globe. From healthcare diagnostics to autonomous vehicles, AI systems are becoming increasingly sophisticated and capable. Recent breakthroughs in natural language processing have enabled machines to understand and generate human-like text with remarkable accuracy. Companies are investing billions of dollars into AI research and development, recognizing its potential to transform business operations and create new opportunities. However, experts also raise concerns about ethical implications, job displacement, and the need for robust regulatory frameworks to ensure responsible AI development and deployment."""),
    "3": ("Health Benefits of Exercise", """Regular physical exercise provides numerous health benefits that extend far beyond weight management. Studies consistently show that people who engage in moderate to vigorous physical activity for at least 150 minutes per week experience lower rates of cardiovascular disease, diabetes, and certain cancers. Exercise also plays a crucial role in mental health, reducing symptoms of depression and anxiety while improving cognitive function and sleep quality. Additionally, maintaining an active lifestyle strengthens bones and muscles, enhances balance and flexibility, and contributes to increased longevity and overall quality of life."""),
    "4": ("E-commerce Growth", """The global e-commerce market has experienced explosive growth over the past decade, fundamentally changing how consumers shop and businesses operate. Online retail sales are projected to exceed 6 trillion dollars by 2024, driven by increased internet penetration, smartphone adoption, and evolving consumer preferences for convenience and variety. The COVID-19 pandemic accelerated this digital transformation, forcing traditional retailers to rapidly develop online presence and omnichannel strategies. Major players like Amazon, Alibaba, and emerging startups continue to innovate with technologies such as AI-powered recommendations, augmented reality try-ons, and same-day delivery services.""")
}

class TextSummarizer:
    def __init__(self, api_key):
        self.api_key = api_key
        self.api_url = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def summarize(self, text, max_length=130, min_length=30):
        payload = {
            "inputs": text,
            "parameters": {
                "max_length": max_length,
                "min_length": min_length,
                "do_sample": False
            }
        }
        
        try:
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    return {
                        "success": True,
                        "summary": result[0].get('summary_text', ''),
                        "error": None
                    }
                else:
                    return {
                        "success": False,
                        "summary": None,
                        "error": "Unexpected API response format"
                    }
            elif response.status_code == 503:
                return {
                    "success": False,
                    "summary": None,
                    "error": "Model is loading, please try again in 20 seconds"
                }
            else:
                return {
                    "success": False,
                    "summary": None,
                    "error": f"API Error: {response.status_code}"
                }
                
        except requests.exceptions.Timeout:
            return {
                "success": False,
                "summary": None,
                "error": "Request timeout. Please try again."
            }
        except Exception as e:
            return {
                "success": False,
                "summary": None,
                "error": str(e)
            }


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
        .examples-section {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            margin-bottom: 20px;
        }
        .examples-section h3 {
            color: #333;
            margin-bottom: 15px;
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
            transform: translateY(-2px);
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
            padding: 10px 20px;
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
        .btn-primary:hover:not(:disabled) {
            background: #5568d3;
            transform: translateY(-2px);
        }
        .btn-primary:disabled {
            background: #ccc;
            cursor: not-allowed;
        }
        .btn-secondary {
            background: #f0f0f0;
            color: #333;
        }
        .btn-secondary:hover {
            background: #e0e0e0;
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
        textarea:focus {
            outline: none;
            border-color: #667eea;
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
        @media (max-width: 768px) {
            .main-content {
                grid-template-columns: 1fr;
            }
            .examples-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🤗 HuggingFace Text Summarizer</h1>
            <p>Автоматичне стискання текстів за допомогою моделі BART</p>
        </div>

        <div class="api-key-section">
            <h3>🔑 API ключ HuggingFace</h3>
            <input type="password" id="apiKey" class="api-key-input" placeholder="Введіть ваш API ключ...">
            <div class="help-text">
                Отримайте безкоштовний ключ на
                <a href="https://huggingface.co/settings/tokens" target="_blank">huggingface.co/settings/tokens</a>
            </div>
        </div>

        <div class="examples-section">
            <h3>📚 Приклади текстів</h3>
            <div id="examplesGrid" class="examples-grid"></div>
        </div>

        <div class="main-content">
            <div class="panel">
                <div class="panel-header">
                    <h2>📝 Вхідний текст</h2>
                    <button class="btn btn-secondary" onclick="clearInput()">🗑️ Очистити</button>
                </div>
                <textarea id="inputText" placeholder="Вставте текст для узагальнення..."></textarea>
                <div class="actions">
                    <span class="char-count">Символів: <strong id="charCount">0</strong></span>
                    <div class="action-buttons">
                        <button class="btn btn-primary" onclick="summarize()" id="summarizeBtn">⚡ Узагальнити</button>
                    </div>
                </div>
            </div>

            <div class="panel">
                <div class="panel-header">
                    <h2>✨ Резюме</h2>
                    <button class="btn btn-secondary" onclick="copySummary()" id="copyBtn" style="display: none;">📋 Копіювати</button>
                </div>
                <div id="outputArea" class="output-area empty">Тут з'явиться узагальнений текст...</div>
                <div id="statsArea"></div>
                <div id="errorArea"></div>
            </div>
        </div>
    </div>

    <script>
        // Елементи DOM
        const inputText = document.getElementById('inputText');
        const outputArea = document.getElementById('outputArea');
        const charCount = document.getElementById('charCount');
        const apiKeyInput = document.getElementById('apiKey');
        const summarizeBtn = document.getElementById('summarizeBtn');
        const copyBtn = document.getElementById('copyBtn');
        const statsArea = document.getElementById('statsArea');
        const errorArea = document.getElementById('errorArea');
        const examplesGrid = document.getElementById('examplesGrid');

        // Підрахунок символів - ВИПРАВЛЕНО
        inputText.addEventListener('input', function() {
            charCount.textContent = inputText.value.length;
        });

        // Завантаження прикладів
        async function loadExamples() {
            try {
                const response = await fetch('/examples');
                const examples = await response.json();
                
                examplesGrid.innerHTML = '';
                examples.forEach(([key, data]) => {
                    const [title, text] = data;
                    const card = document.createElement('div');
                    card.className = 'example-card';
                    card.onclick = () => loadExample(key);
                    card.innerHTML = `
                        <div class="example-title">${title}</div>
                        <div class="example-length">${text.length} символів</div>
                    `;
                    examplesGrid.appendChild(card);
                });
            } catch (error) {
                console.error('Error loading examples:', error);
            }
        }

        // Завантаження конкретного прикладу
        async function loadExample(key) {
            try {
                const response = await fetch('/examples/' + key);
                const data = await response.json();
                inputText.value = data.text;
                charCount.textContent = data.text.length;
                clearOutput();
            } catch (error) {
                console.error('Error loading example:', error);
                showError('Помилка завантаження прикладу');
            }
        }

        // Очищення вводу - ВИПРАВЛЕНО
        function clearInput() {
            inputText.value = '';
            charCount.textContent = '0';
            clearOutput();
        }

        // Очищення виводу
        function clearOutput() {
            outputArea.className = 'output-area empty';
            outputArea.textContent = 'Тут з\'явиться узагальнений текст...';
            copyBtn.style.display = 'none';
            statsArea.innerHTML = '';
            errorArea.innerHTML = '';
        }

        // Узагальнення тексту - ВИПРАВЛЕНО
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

            // Показати завантаження
            outputArea.className = 'output-area loading';
            outputArea.innerHTML = '<div class="spinner"></div><p>Обробка тексту...</p>';
            summarizeBtn.disabled = true;
            statsArea.innerHTML = '';
            errorArea.innerHTML = '';
            copyBtn.style.display = 'none';

            try {
                const response = await fetch('/summarize', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        text: text,
                        api_key: apiKey
                    })
                });

                const data = await response.json();

                if (response.ok && data.success) {
                    // Показати результат
                    outputArea.className = 'output-area';
                    outputArea.textContent = data.summary;
                    copyBtn.style.display = 'block';

                    // Показати статистику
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

        // Копіювання результату
        function copySummary() {
            const text = outputArea.textContent;
            navigator.clipboard.writeText(text).then(() => {
                const originalText = copyBtn.textContent;
                copyBtn.textContent = '✅ Скопійовано!';
                setTimeout(() => {
                    copyBtn.textContent = originalText;
                }, 2000);
            }).catch(err => {
                console.error('Failed to copy:', err);
            });
        }

        // Показати помилку
        function showError(message) {
            outputArea.className = 'output-area empty';
            outputArea.textContent = 'Тут з\'явиться узагальнений текст...';
            errorArea.innerHTML = `
                <div class="error">
                    <strong>❌ Помилка:</strong> ${message}
                </div>
            `;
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
    """Повертає список прикладів"""
    return jsonify(list(EXAMPLES.items()))

@app.route('/examples/<key>')
def get_example(key):
    """Повертає конкретний приклад"""
    if key in EXAMPLES:
        title, text = EXAMPLES[key]
        return jsonify({"text": text, "title": title})
    return jsonify({"error": "Example not found"}), 404

@app.route('/summarize', methods=['POST'])
def summarize():
    """Узагальнює текст"""
    data = request.get_json()
    
    text = data.get('text', '').strip()
    api_key = data.get('api_key', '').strip()
    
    if not text:
        return jsonify({"success": False, "error": "Текст не введено"}), 400
    
    if not api_key:
        return jsonify({"success": False, "error": "API ключ не введено"}), 400
    
    # Створюємо summarizer та викликаємо API
    summarizer = TextSummarizer(api_key)
    result = summarizer.summarize(text)
    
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
        return jsonify({
            "success": False,
            "error": result["error"]
        }), 500

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 HuggingFace Summarizer Web App")
    print("="*60)
    print("\n📍 Відкрийте у браузері: http://localhost:5000")
    print("⚠️  Натисніть Ctrl+C для зупинки сервера\n")
    
    # Виправлено для Windows - вимкнено reloader
    app.run(debug=False, host='127.0.0.1', port=5000, use_reloader=False)