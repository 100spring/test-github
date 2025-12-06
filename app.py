from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html", error=None)

@app.route('/ketqua', methods=["POST"])
def result():
    try:
        toan = float(request.form.get('toan'))
        van = float(request.form.get('van'))
        anh = float(request.form.get('anh'))
    except:
        return render_template("index.html", error="Dữ liệu không hợp lệ!")

    for diem in (toan, van, anh):
        if diem < 0 or diem > 10:
            return render_template("index.html", error="Điểm phải nằm trong khoảng từ 0 đến 10!")
    
    if min(toan, van, anh) >= 5 and ((toan + anh + van) >= 15):
        ketqua = "Đậu"
    else:
        ketqua = "Rớt"

    return render_template("result.html", ketqua=ketqua)
    
if __name__ == "__main__":
    app.run(debug=True)