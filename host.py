from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route('/pdf')
def serve_pdf():
    return send_from_directory('output', 'test.pdf')

if __name__ == '__main__':
    app.run(debug=True) 