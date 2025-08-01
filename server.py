from flask import Flask,  request, jsonify
from model import credit_model
import os


app = Flask(__name__)
UPLOAD_FOLDER = './uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {'pdf'}

@app.route('/', methods=['GET'])
def welcome():
    return "You are ON Server"

@app.route('/credit_score', methods=['POST'])
def process_invoice():
    if request.is_json:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Missing data in request'}), 400

        Age = data.get('Age')
        Annual_Income = data.get('Annual_Income')
        Num_Bank_Accounts = data.get('Num_Bank_Accounts')
        Num_Credit_Card = data.get('Num_Credit_Card')
        Interest_Rate = data.get('Interest_Rate')
        Num_of_Loan = data.get('Num_of_Loan')
        Monthly_Inhand_Salary = data.get('Monthly_Inhand_Salary')
        Outstanding_Debt = data.get('Outstanding_Debt')
        Credit_History_Age = data.get('Credit_History_Age')
        Total_EMI_per_month = data.get('Total_EMI_per_month')
        Changed_Credit_Limit = data.get('Changed_Credit_Limit')
        Amount_invested_monthly = data.get('Amount_invested_monthly')
        Monthly_Balance = data.get('Monthly_Balance')
        Student_loan = data.get('Student_loan')
        Auto_loan = data.get('Auto_loan')
        Mortgage_loan = data.get('Mortgage_loan')
        Payday_loan = data.get('Payday_loan')
        Home_equity_loan = data.get('Home_equity_loan')
        Personal_loan = data.get('Personal_loan')

        financial_data = [Age,	Annual_Income,	Num_Bank_Accounts,	Num_Credit_Card,	
               Interest_Rate,	Num_of_Loan,	Monthly_Inhand_Salary,	
               Outstanding_Debt,	Credit_History_Age,	Total_EMI_per_month,	
               Changed_Credit_Limit,	Amount_invested_monthly,	Monthly_Balance,	
               Student_loan,	Auto_loan,	Mortgage_loan,	Payday_loan,	
               Home_equity_loan,	Personal_loan]
        try:
            json_data = credit_model(financial_data)
            return jsonify({'True_Score': json_data})
    
        except Exception as e:
            return jsonify({'error': str(e)}), 500

    elif 'files' not in request.files:
        return jsonify({'error': 'No file uploaded in the request'}), 400

    # financial_data  = request.form.get('financial_data', -1)
    Age = request.form.get('Age')
    Annual_Income = request.form.get('Annual_Income')
    Num_Bank_Accounts = request.form.get('Num_Bank_Accounts')
    Num_Credit_Card = request.form.get('Num_Credit_Card')
    Interest_Rate = request.form.get('Interest_Rate')
    Num_of_Loan = request.form.get('Num_of_Loan')
    Monthly_Inhand_Salary = request.form.get('Monthly_Inhand_Salary')
    Outstanding_Debt = request.form.get('Outstanding_Debt')
    Credit_History_Age = request.form.get('Credit_History_Age')
    Total_EMI_per_month = request.form.get('Total_EMI_per_month')
    Changed_Credit_Limit = request.form.get('Changed_Credit_Limit')
    Amount_invested_monthly = request.form.get('Amount_invested_monthly')
    Monthly_Balance = request.form.get('Monthly_Balance')
    Student_loan = request.form.get('Student_loan')
    Auto_loan = request.form.get('Auto_loan')
    Mortgage_loan = request.form.get('Mortgage_loan')
    Payday_loan = request.form.get('Payday_loan')
    Home_equity_loan = request.form.get('Home_equity_loan')
    Personal_loan = request.form.get('Personal_loan')

    financial_data = [Age,	Annual_Income,	Num_Bank_Accounts,	Num_Credit_Card,	
               Interest_Rate,	Num_of_Loan,	Monthly_Inhand_Salary,	
               Outstanding_Debt,	Credit_History_Age,	Total_EMI_per_month,	
               Changed_Credit_Limit,	Amount_invested_monthly,	Monthly_Balance,	
               Student_loan,	Auto_loan,	Mortgage_loan,	Payday_loan,	
               Home_equity_loan,	Personal_loan]

    results = []
    try:
        json_data = credit_model(financial_data)
        results.append({
            'True_Score':json_data,
        })
            
    except Exception as e:
        results.append({
            "status": "error",
            "message": str(e)
        })
           

    return jsonify(results), 200

if __name__ == '__main__':
    app.run(debug=True)
