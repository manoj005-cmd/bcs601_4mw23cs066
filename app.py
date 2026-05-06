from flask import Flask, render_template, request
import math

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result = ""

    if request.method == 'POST':

        if 'factorial' in request.form:
            num = int(request.form['number'])
            result = f"Factorial of {num} is {math.factorial(num)}"

        elif 'reverse' in request.form:
            text = request.form['text']
            result = f"Reversed String: {text[::-1]}"

        elif 'hcf_lcm' in request.form:
            a = int(request.form['num1'])
            b = int(request.form['num2'])

            hcf = math.gcd(a, b)
            lcm = (a * b) // hcf

            result = f"HCF = {hcf}, LCM = {lcm}"

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)