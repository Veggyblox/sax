from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculate():
    number_of_vowels = None
    input_string = ""
    
    if request.method == 'POST' and 'input_string' in request.form:
        input_string = request.form.get('input_string')
        number_of_vowels = 0
        
        # Convert string to lowercase for easy comparison
        lower_str = input_string.lower()
        
        # Count vowels
        for char in lower_str:
            if char in 'aeiou':
                number_of_vowels += 1
                
    return render_template('index.html', number_of_vowels=number_of_vowels, input_string=input_string)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
