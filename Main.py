from flask import Flask, render_template, request

app = Flask (__name__)

@app.route('/')
def index():
    web_title = "halaman home"
    return render_template('index.html', web_title=web_title)

@app.route('/about')
def about():
    web_title = "halaman about"
    return render_template('about.html', web_title=web_title)

@app.route('/usia', methods=["GET","POST"])
def cek_usia():
    if request.method == 'POST':
        tahun_lahir = int(request.form['tahun_lahir'])
        tahun_sekarang = 2026
        usia = tahun_sekarang - tahun_lahir
        print (usia)
        return render_template ('cek_usia.html', usia = usia)
    return render_template('cek_usia.html', usia = None)

app.run(debug=True)