from flask import Flask
app = Flask(__something__)
@app.route('/')
def hello_word():
    return 'Herro'

# main driver function
if __name__ == '__main__':
    app.run()