from flask import Flask, render_template, request
#hocam çoğu kısımda dosya lazımdı evet ancak ben bunu vsioldan aktardım evet burda çalışmaz ama zordu başardım ve hocam arka planlara ortalamam lazım o yüzden aı kullandım haberiniz olsun
app = Flask(__name__)


@app.route('/')
def index():
    
    araba_listesi = ["Tesla Model S", "Porsche 911", "Tofaş Şahin", "Audi RS6", "Ford Mustang"]
    return render_template('index.html', arabalar=araba_listesi)


@app.route('/secim-yap', methods=['POST'])
def secim_yap():
    
    secilen = request.form.get('araba_secimi')
    return render_template('sonuc.html', araba=secilen)

if __name__ == '__main__':
   
    app.run(debug=True)
  <!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Araba Seçme Sitesi</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; text-align: center; background-color: #f0f2f5; padding-top: 50px; }
        .container { background: white; padding: 30px; border-radius: 15px; display: inline-block; shadow: 0 4px 8px rgba(0,0,0,0.1); }
        select { padding: 10px; width: 200px; border-radius: 5px; border: 1px solid #ccc; margin-bottom: 20px; }
        button { padding: 10px 25px; background-color: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer; }
        button:hover { background-color: #0056b3; }
    </style>
</head>
<body>
    <div class="container">
        <h1> Araba Seçim Paneli</h1>
        <p>Lütfen sürmek istediğin arabayı seç:</p>
        
        <form action="/secim-yap" method="POST">
            <select name="araba_secimi">
                {% for araba in arabalar %}
                    <option value="{{ araba }}">{{ araba }}</option>
                {% endfor %}
            </select>
            <br>
            <button type="submit">Seçimi Onayla</button>
        </form>
    </div>
</body>
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Seçim Sonucu</title>
    <style>
        body { font-family: sans-serif; text-align: center; background-color: #28a745; color: white; padding-top: 100px; }
        .result-box { background: rgba(255, 255, 255, 0.2); padding: 40px; border-radius: 20px; display: inline-block; }
        a { color: white; text-decoration: underline; }
    </style>
</head>
<body>
    <div class="result-box">
        <h1>Harika Seçim! </h1>
        <h2>Şu an yola çıkmaya hazırsın: <br> <strong>{{ araba }}</strong></h2>
        <br>
        <p><a href="/">← Başka bir araba seç</a></p>
    </div>
</body>
</html>
</html>
