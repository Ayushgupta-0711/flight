import mysql.connector as mc

conn = mc.connect(user='root', password='ayush@#11', host='localhost', database='logistic')

if conn.is_connected():
    print("You are connected.")
else:
    print('Unable to connect.')

mycursor = conn.cursor()


query = """CREATE TABLE classify(
    gender VARCHAR(10),
    customer_type VARCHAR(20),
    type_of_travel VARCHAR(20),
    travelClass VARCHAR(30),
    age INT,
    flight_distance INT,
    inflight_entertainment INT,
    baggage_handling INT,
    cleanliness INT,
    departure_delay INT,
    arrival_delay INT,
    predicted INT
)
"""


mycursor.execute(query)
print('Your table is created.')

mycursor.close()
conn.close()