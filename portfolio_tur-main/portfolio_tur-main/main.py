# Import
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

# İçerik sayfasını çalıştırma
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit_form():
    # Veri toplama için değişkenleri tanımlayın
    text = request.form['text']
    email = request.form['email']
    with open('form.txt') as f:
        f.write(text)
        f.write(email)
    # Verilerinizi kaydedebilir veya e-posta ile gönderebilirsiniz
    return render_template('index.html', 
                           # Değişkenleri buraya yerleştirin
                           text=text,
                           email=email,
                           )



# Dinamik beceriler
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')
    button_html = request.form.get('button_html')
    button_db = request.form.get('button_db')

    email = request.form.get("email")
    text = request.form.get("text")
    
            

    
    return render_template('index.html', button_python=button_python, button_discord=button_discord, button_html=button_html, button_db=button_db, email=email, text=text)


if __name__ == "__main__":
    app.run(debug=True)
