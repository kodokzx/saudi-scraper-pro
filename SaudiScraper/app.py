from flask import Flask, render_template, request, jsonify
from scrape_saudi import scrape_university_programs

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/scrape', methods=['POST'])
def api_scrape():
    data = request.json
    urls = data.get('urls', [])
    
    if not urls:
        return jsonify({'error': 'URL tidak boleh kosong'}), 400
        
    all_data = []
    
    for url in urls:
        url = url.strip()
        if url:
            try:
                univ_name, programs = scrape_university_programs(url)
                if programs:
                    all_data.extend(programs)
            except Exception as e:
                print(f"Error pada {url}: {e}")
                
    return jsonify({'data': all_data})

if __name__ == '__main__':
    # Run the server
    app.run(host='127.0.0.1', port=5000, debug=True)
