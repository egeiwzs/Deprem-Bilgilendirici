from flask import Flask, jsonify, render_template
import requests

app = Flask(__name__)

# AFAD veya Kandilli verilerini çeken fonksiyon
def get_earthquake_data():
    try:
        # Örnek olarak Kandilli verisini kullanan popüler bir API (Daha stabil JSON verir)
        # Alternatif AFAD linki: https://deprem.afad.gov.tr/apiserver/declared.json (Bazen token ister)
        url = "https://api.orhanaydogdu.com.tr/deprem/kandilli/live"
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            # İlk 20 depremi alalım
            return data['result'][:20]
        else:
            return []
    except Exception as e:
        print(f"Hata: {e}")
        return []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/depremler')
def api_depremler():
    depremler = get_earthquake_data()
    return jsonify(depremler)

if __name__ == '__main__':
    app.run(debug=True)