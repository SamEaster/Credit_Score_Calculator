import numpy as np
import pickle

def min_max_scale(df):
    target = df['Calculated_CIBIL'].copy()
    mn = df['Calculated_CIBIL'].min()
    mx = df['Calculated_CIBIL'].max()
    scaled = (target-mn)/(mx-mn)
    return scaled

def Prediction_model2(x_val, model):
    prediction = []
    for val in x_val:
        pre = model.predict([val])
        pre = pre.squeeze()
        pre = (np.tanh(pre) + 1) / 2
        pre = (850-300)*pre + 300
        prediction.append(pre)
    return round(prediction[0], 2)

def credit_model(inputs):
    p_scaler_x = pickle.load(open('credit_score_x_scaler.pkl','rb'))
    model = pickle.load(open('credit_score_model.pkl','rb'))
    ip = np.array(inputs).reshape(1,len(inputs))
    scaled_ip = p_scaler_x.transform(ip)
    pred = Prediction_model2(scaled_ip, model)
    return pred


# if __name__=='__main__':
#     # ''''Age', 'Annual_Income', 'Num_Bank_Accounts', 'Num_Credit_Card',
#     #    'Interest_Rate', 'Num_of_Loan', 'Monthly_Inhand_Salary',
#     #    'Outstanding_Debt', 'Credit_History_Age', 'Total_EMI_per_month',
#     #    'Changed_Credit_Limit', 'Amount_invested_monthly', 'Monthly_Balance',
#     #    'student_loan', 'auto_loan', 'mortgage_loan', 'payday_loan',
#     #    'home_equity_loan', 'personal_loan'
#     #    '''
    
#     ip = [28, 3664100.600, 12.0, 6.0,
#         15, 2, 300848.833, 
#         146795.0, 355.0, 3746.3595, 
#         102.0, 2087.5990, 33859.453, 
#         0.0, 0.0, 1.0, 1.0, 
#         1.0, 1.0]
#     print(ip,'-->',credit_model(np.array(ip)))

