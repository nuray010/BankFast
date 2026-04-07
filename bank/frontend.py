import streamlit as st
import requests
from main import loan_intent_list

st.title('Project of Bank')

api_url = 'http://127.0.0.1:8000/Prediction/'

person_age = st.number_input ('Возраст', min_value=0,
                              max_value=100, value=20, step=1)
person_gender = st.selectbox ('Gender',['male' , 'female'])
person_education = st. selectbox ( 'Education', ['Bachelor', 'Doctorate', 'High School', 'Master', 'Associate'])
person_income = st.number_input ('Income', min_value=0.0, step=500.0)
person_emp_exp = st.number_input ('Internship', min_value=0, step=1)
person_home_ownership = st.selectbox('Home', ['OTHER', 'OWN', 'RENT', 'MORTGAGE'])
loan_amnt  = st.number_input('Amount of credit', min_value=0.0, step=500.0)
loan_intent = st.selectbox('Goal of credit', ['EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE', 'DEBTCONSOLIDATION'])
loan_int_rate = st.number_input('interest rate', min_value=0.0,)
loan_percent_income = st.number_input('credit income', min_value=0.0, max_value=1.0)
cb_person_cred_hist_length = st.number_input('Length of credit history', min_value=0.0, step=0.1)
credit_score = st.number_input('Score of credit',  min_value=0, step=10)
previous_loan_defaults_on_file = st.selectbox('Default', ['Yes', 'No'])

bank_data = {
    "person_age": person_age,
    "person_gender": person_gender,
    "person_education": person_education,
    "person_income": person_income,
    "person_emp_exp": person_emp_exp,
    "person_home_ownership": person_home_ownership,
    "loan_amnt": loan_amnt,
    "loan_intent": loan_intent,
    "loan_int_rate": loan_int_rate,
    "loan_percent_income": loan_percent_income,
    "cb_person_cred_hist_length": cb_person_cred_hist_length,
    "credit_score": credit_score,
    "previous_loan_defaults_on_file": previous_loan_defaults_on_file
}

if st.button("Checking"):
    try:
        answer = requests.post(api_url, json=bank_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            # st.success(f"Результат: {result.get('result')}")
            st.json(result)
        else:
            st.error(f'Error!: {answer.status_code}')

    except requests.exceptions.RequestException:
        st.error('Can not connect to API')