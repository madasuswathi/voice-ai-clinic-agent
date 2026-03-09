import json

FILE = "database/appointments.json"

def load_data():

    try:
        with open(FILE,"r") as f:
            return json.load(f)

    except:
        return []

def save_data(data):

    with open(FILE,"w") as f:
        json.dump(data,f,indent=4)

def book_appointment(name,date,doctor):

    data = load_data()

    appointment = {
        "name":name,
        "date":date,
        "doctor":doctor,
        "status":"booked"
    }

    data.append(appointment)

    save_data(data)

    return "Appointment booked successfully"

def cancel_appointment(name):

    data = load_data()

    for a in data:
        if a["name"] == name:
            a["status"] = "cancelled"

    save_data(data)

    return "Appointment cancelled"

def reschedule_appointment(name,new_date):

    data = load_data()

    for a in data:
        if a["name"] == name:
            a["date"] = new_date

    save_data(data)

    return "Appointment rescheduled"