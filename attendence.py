from flask import Flask, request, render_template_string
import time
import hashlib
import json
from datetime import datetime

app = Flask(__name__)
class Blockchain:
    def __init__(self):
        self.chain = []
        self.current_transactions = []
        # Create the Genesis Block
        self.create_block(proof=100, previous_hash='1')

    def create_block(self, proof, previous_hash):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time.time(),
            'transactions': self.current_transactions,
            'proof': proof,
            'previous_hash': previous_hash
        }
        self.current_transactions = []
        self.chain.append(block)
        return block

    def add_transaction(self, emp_id, emp_name, date, time_in, time_out):
        self.current_transactions.append({
            'employee_id': emp_id,
            'employee_name': emp_name,
            'date': date,
            'time_in': time_in,
            'time_out': time_out
        })
        return self.last_block['index'] + 1

    @staticmethod
    def hash(block):
        encoded_block = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded_block).hexdigest()

    @property
    def last_block(self):
        return self.chain[-1]

    def proof_of_work(self, last_proof):
        proof = 0
        while not self.valid_proof(last_proof, proof):
            proof += 1
        return proof

    @staticmethod
    def valid_proof(last_proof, proof):
        guess = f"{last_proof}{proof}".encode()
        guess_hash = hashlib.sha256(guess).hexdigest()
        return guess_hash[:4] == "0000"

blockchain = Blockchain()

template = '''
<!DOCTYPE html>
<html>
<head>
    <title>Blockchain-Powered Employee Attendance Management System</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: #f4f6f8;
            margin: 40px;
        }
        h1, h2 {
            color: #333;
        }
        form {
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 3px 8px rgba(0,0,0,0.1);
            max-width: 500px;
            margin-bottom: 40px;
        }
        input, button {
            padding: 10px;
            margin: 8px 0;
            width: 100%;
            box-sizing: border-box;
            font-size: 15px;
        }
        button {
            background: #0078D7;
            color: white;
            border: none;
            cursor: pointer;
            border-radius: 5px;
        }
        button:hover {
            background: #005A9E;
        }
        .block {
            background: white;
            padding: 15px;
            margin-bottom: 15px;
            border-left: 5px solid #0078D7;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
            max-width: 900px;
            border-radius: 6px;
        }
        pre {
            white-space: pre-wrap;
            word-wrap: break-word;
        }
        .footer {
            margin-top: 50px;
            color: gray;
            font-size: 14px;
        }
    </style>
</head>
<body>

    <h1>💼 Blockchain-Powered Employee Attendance Management System</h1>

    <form action="/add_attendance" method="post">
        <input type="text" name="employee_id" placeholder="Employee ID" required>
        <input type="text" name="employee_name" placeholder="Employee Name" required>
        <input type="date" name="date" required>
        <input type="time" name="time_in" placeholder="Time In" required>
        <input type="time" name="time_out" placeholder="Time Out" required>
        <button type="submit">Add Attendance Record</button>
    </form>

    <h2>🧾 Blockchain Ledger (Attendance Records)</h2>
    {% for block in chain %}
        <div class="block">
            <pre>{{ block | tojson(indent=2) }}</pre>
        </div>
    {% endfor %}

    <div class="footer">
        <p>© 2025 Employee Attendance Blockchain System</p>
    </div>

</body>
</html>
'''
@app.route('/')
def index():
    return render_template_string(template, chain=blockchain.chain)

@app.route('/add_attendance', methods=['POST'])
def add_attendance():
    emp_id = request.form['employee_id']
    emp_name = request.form['employee_name']
    date = request.form['date']
    time_in = request.form['time_in']
    time_out = request.form['time_out']

    blockchain.add_transaction(emp_id, emp_name, date, time_in, time_out)

    last_proof = blockchain.last_block['proof']
    proof = blockchain.proof_of_work(last_proof)
    previous_hash = blockchain.hash(blockchain.last_block)
    blockchain.create_block(proof, previous_hash)

    return render_template_string(template, chain=blockchain.chain)

if __name__ == '__main__':
    app.run(debug=True)
