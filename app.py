import mysql.connector as mc
from flask import Flask, render_template, url_for, request, redirect
app = Flask(__name__)
conn = mc.connect(user='root', password='ayush@#11', host='localhost', database='logistic')
import joblib
model = joblib.load("logistic_regression.lb")

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/application')
def application():
    return render_template('user_data.html') 

@app.route('/userdata', methods=['GET', 'POST'])
def userdata():
    if request.method == 'POST':
        gender = int(request.form['gender'])  
        customer_type = int(request.form['customer_type'])
        type_of_travel = int(request.form['typeoftravel'])
        travelClass = str(request.form['travelClass'])
        age = int(request.form['age'])
        flight_distance = int(request.form['flightDistance'])
        inflight_entertainment = int(request.form['inflightEntertainment'])
        baggage_handling = int(request.form['baggageHandling'])
        cleanliness = int(request.form['cleanliness'])
        departure_delay = int(request.form['departureDelay'])
        arrival_delay = int(request.form['arrivalDelay'])

        
        Class_Eco = 0
        Class_Eco_Plus = 0
        if travelClass == '0':
            Class_Eco = 1
            Class_Eco_Plus = 0
            
        elif travelClass == '1':
            Class_Eco = 0
            Class_Eco_Plus = 1
        else:
            Class_Eco = 0
            Class_Eco_Plus = 0


    
        unseen_data_points = [[gender, customer_type, type_of_travel, Class_Eco, Class_Eco_Plus, age, flight_distance, inflight_entertainment, baggage_handling, cleanliness, departure_delay, arrival_delay]]
        
        output = model.predict(unseen_data_points)[0]

        query = """INSERT INTO classify(Gender, Customer_Type, Type_of_Travel, travelClass, age, flight_distance, inflight_entertainment, baggage_handling, cleanliness, departure_delay, arrival_delay, predicted)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
        mycursor = conn.cursor()
        details = (gender, customer_type, type_of_travel, travelClass, age, flight_distance, inflight_entertainment, baggage_handling, cleanliness, departure_delay, arrival_delay, int(output))

        mycursor.execute(query, details)
        conn.commit()
        mycursor.close()

        if output == 0:
            return f"Passenger is not satisfied."
        else:
            return f"Passenger is satisfied."

@app.route('/history')
def history():
    
    conn = mc.connect(user="root", host="localhost", password="ayush@#11", database='logistic')
    mycursor = conn.cursor()
    query = "SELECT * FROM classify"  
    mycursor.execute(query)
    data = mycursor.fetchall()

    mycursor.close()
    conn.close()

    return render_template('history.html', userdetails=data)

if __name__ == "__main__":
    app.run(debug=True)

