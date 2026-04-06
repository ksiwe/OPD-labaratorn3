from flask import Flask, request, render_template

app=Flask(__name__)
def passwort(p):
    if len(p)<8:
        return "Слабый пароль", "red"
    if p.isalpha() or p.isdigit():
        return "Средний пароль(добавте символы 123 или символы abc)", "orange"
    return "Сильный пароль", "green"

@app.route('/', methods=['GET', 'POST'])
def main():
    res=""
    clr="black"
    if request.method == 'POST':
        p=request.form.get('num_1')
        res, clr = passwort(p)
    return render_template("index.html", ans=res, color=clr)
if __name__ == '__main__':
    app.run(debug=True)




