from flask import Flask, render_template, request
import math
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():

    result = ""

    if request.method == 'POST':

        # Factorial
        if 'factorial' in request.form:
            num = int(request.form['number'])
            fact = math.factorial(num)
            result = f"Factorial of {num} is {fact}"

        # Reverse String
        elif 'reverse' in request.form:
            text = request.form['text']
            reversed_text = text[::-1]
            result = f"Reversed String: {reversed_text}"

        # HCF and LCM
        elif 'hcf_lcm' in request.form:
            a = int(request.form['num1'])
            b = int(request.form['num2'])

            hcf = math.gcd(a, b)
            lcm = (a * b) // hcf

            result = f"HCF = {hcf}, LCM = {lcm}"

    return render_template('index.html', result=result)

# Main Function
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)