from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel
import joblib

model = joblib.load('bank_model (1).pkl')
scaler = joblib.load('bank_scaler (1).pkl')

bank_app = FastAPI()


gender_list = ['male']
education_list = ['Bachelor', 'Doctorate', 'High School', 'Master']
home_list = ['OWNER', 'OTHER', 'RENT']
loan_intent_list = ['EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE']
class BankSchema(BaseModel):
    person_age: float
    person_gender: str
    person_education: str
    person_income: float
    person_emp_exp:int
    person_home_ownership:str
    loan_amnt: float
    loan_intent:str
    loan_int_rate:float
    loan_percent_income:float
    cb_person_cred_hist_length:float
    credit_score:int
    previous_loan_defaults_on_file:str




@bank_app.post('/Prediction',response_model=dict)
async def predict_person(bank:BankSchema):
    bank_dict = bank.dict()

    person_gender = bank_dict.pop('person_gender')
    gender1_0 = [
        1 if person_gender == i else 0 for i in gender_list
    ]

    person_education = bank_dict.pop('person_education')
    person_education_1_0 = [
        1 if person_education == i else 0 for i in education_list
    ]

    home = bank_dict.pop('person_home_ownership')
    home_1_0 = [
        1 if home == i else 0 for i in home_list
    ]
    loan_intent = bank_dict.pop('loan_intent')
    loan_int_rate_1_0 = [
        1 if loan_intent == i else 0 for i in loan_intent_list
    ]
    previous = bank_dict.pop('previous_loan_defaults_on_file')
    previous_1_0 = [
        1 if previous == 'Yes' else 0,
    ]

    bank_data = list(bank_dict.values()) + gender1_0 + person_education_1_0 + home_1_0 + loan_int_rate_1_0 + previous_1_0
    scaled_data = scaler.transform([bank_data])
    pred = model.predict(scaled_data)
    final_predict = 'Approved' if pred == 1 else 'Rejected'
    return {'Answer': final_predict}


if __name__ == '__main__':
    uvicorn.run(bank_app,host='127.0.0.1',port=8000)
