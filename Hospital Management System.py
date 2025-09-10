import csv
import datetime
from datetime import *

f=open('patients.csv','a')
f.close()
f=open('doctors.csv','a')
f.close()
f=open('appointments.csv','a')
f.close()
f=open('medical_history.csv', 'a', newline='')
f.close()




#PATIENT FUNCTIONS

# Function to register a patient
def register_patient():
    ID = input("Enter patient's ID: ")
    with open('patients.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if ID == rec[0]:
                print('Patient with this ID already exists!')
                return

    
    name = input("Enter patient's name: ")

    sex = input("Enter patient's sex (M/F):")
    if sex in 'mM':
        sex = 'Male'
    elif sex in 'fF':
        sex = 'Female'
    else:
        print('Invalid!')
        return

    #Calculating age from DOB
    dob = input("Enter patient's Date of Birth (DD/MM/YYYY):")
    Dob = datetime.strptime(dob, '%d/%m/%Y')
    DOB = Dob.date()
    today = date.today()
    age = today.year - DOB.year
    if (today.month, today.day) < (DOB.month, DOB.day):
        age -= 1

    
    contact = int(input("Enter patient's contact number: "))

    email = input("Enter patient's email: ")

    with open('patients.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([ID ,name.title(),sex, DOB, age, contact, email])

    print("Patient registered successfully!")



# Function to search for a patient
def search_patient():
    ID = input("Enter patient's ID: ")

    with open('patients.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if ID == rec[0] :
                print("Patient found!")
                print("Name:", rec[1])
                print("Sex:", rec[2])
                print("Date of Birth:", rec[3])
                print("Age:", rec[4])
                print("Contact:", rec[5])
                print("Email:", rec[6])
                break
        else:
            print("Patient not found!")


#Function to delete patient
def delete_patient():
    pid=input('Enter patient id:')
    
    f= open('patients.csv')
    r=csv.reader(f)
    for rec in r:
        if rec[0]==pid:
            break
    else:
        print('Patient does not exist!')
        return
    
    l=[]
    f.seek(0)
    for i in r:
        if pid!=i[0]:
            l.append(i)
    f.close()

    f=open('patients.csv','w',newline='')
    cw=csv.writer(f)
    for i in l:
        cw.writerow(i)
    f.close()
    print('Patient deleted')



#Function to display patients
def display_patient():
    """
    Display all patients' information.
    """
    with open('patients.csv', 'r') as f:
        r = csv.reader(f)
        print("Patients' Information:")
        for i in r:
            print('\nPatient ID:',i[0])
            print('Patient Name:',i[1])
            print('Contact no:',i[5])
        


def update_patient():
    ID = input("Enter patient's ID: ")
    with open('patients.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if ID == rec[0]:
                break
        else:
            print("Patient does not exist!")
            return

        l=[]
        f.seek(0)
        for i in reader:
            if ID!=i[0]:
                l.append(i)
            else:
                name = input("Enter patient's name: ")

                sex = input("Enter patient's sex (M/F):")
                if sex in 'mM':
                    sex = 'Male'
                elif sex in 'fF':
                    sex = 'Female'
                else:
                    print('Invalid!')
                    return

                #Calculating age from DOB
                dob = input("Enter patient's Date of Birth (DD/MM/YYYY):")
                Dob = datetime.strptime(dob, '%d/%m/%Y')
                DOB = Dob.date()
                today = date.today()
                age = today.year - DOB.year
                if (today.month, today.day) < (DOB.month, DOB.day):
                    age -= 1

            
                contact = int(input("Enter patient's contact number: "))

                email = input("Enter patient's email: ")

                l.append([ID ,name.title(),sex, DOB, age, contact, email])

    with open('patients.csv','w', newline='') as f:
        writer = csv.writer(f)
        for i in l:
            writer.writerow(i)

    print("Patient updated successfully!")





#DOCTOR FUNCTIONS

            



# Function to register a doctor
def register_doctor():
    print('(Time must be entered in 24 hour format.)\n')
    did = input("Enter doctor's ID: ")

    with open('doctors.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if did == rec[0]:
                print('Doctor with this ID already exists!')
                return
    
    name = input("Enter doctor's name: ")
    specialization = input("Enter doctor's specialization: ")
    contact = int(input("Enter doctor's contact number: "))
    email = input("Enter doctor's email: ")
    
    print("Enter doctor's available timing: ")
    start = input("Enter start time: ")
    start = datetime.strptime(start,'%H:%M').time()
   
    end = input("Enter end time: ")
    end = datetime.strptime(end,'%H:%M').time()

    if (end.hour,end.minute) < (start.hour, start.minute):
        print('End time cannot be before Start time')
        return
    

    with open('doctors.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([did, name.title(), specialization.title(), contact, email, start, end])

    print("Doctor registered successfully!")

# Function to search for a doctor
def search_doctor():
    did = input("Enter doctor's ID: ")

    with open('doctors.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if str(rec[0]) == str(did):
                print("Doctor found!")
                print("Name:", rec[1])
                print("Specialization:", rec[2])
                print("Contact:", rec[3])
                print("Email:", rec[4])
                print("Available Time: ", datetime.strptime(rec[5],'%H:%M:%S').time(), "-", datetime.strptime(rec[6],'%H:%M:%S').time())
                break
        else:
            print("Doctor not found!")



#Function to delete doctor
def delete_doctor():
    did=input("Enter doctor's id:")
    
    f= open('doctors.csv')
    r=csv.reader(f)
    for rec in r:
        if rec[0]==did:
            break
    else:
        print('Doctor does not exist!')
        return
    
    m=[]
    f.seek(0)
    for i in r:
        
        if did!=i[0]:
            m.append(i)
            
    f.close()

    f=open('doctors.csv','w',newline='')
    cw=csv.writer(f)
    for i in m:
        cw.writerow(i)
    f.close()
    print('Doctor deleted')


#Function to display doctors            
def display_doctor():
    """
    Display all doctors' information.
    """
    with open('doctors.csv', 'r') as f:
        r = csv.reader(f)
        print("Doctors' Information:")
        for i in r:
            print("\nDoctor's ID:",i[0])
            print('Name:',i[1])
            print("Specialization:", i[2])


def update_doctor():
    print('(Time must be entered in 24 hour format.)\n')
    did = input("Enter doctor's ID: ")

    with open('doctors.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if did == rec[0]:
                break
        else:
            print("Doctor does not exist!")
            return

        l=[]
        f.seek(0)
        for i in reader:
            if did !=i[0]:
                l.append(i)

            else:
                name = input("Enter doctor's name: ")
                specialization = input("Enter doctor's specialization: ")
                contact = int(input("Enter doctor's contact number: "))
                email = input("Enter doctor's email: ")
            
                print("Enter doctor's available timing: ")
                start = input("Enter start time: ")
                start = datetime.strptime(start,'%H:%M').time()
           
                end = input("Enter end time: ")
                end = datetime.strptime(end,'%H:%M').time()

                if (end.hour,end.minute) < (start.hour, start.minute):
                    print('End time cannot be before Start time')
                    return
                l.append([did, name.title(), specialization.title(), contact, email, start, end])
    

    with open('doctors.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        for i in l:
            writer.writerow(i)

    print("Doctor updated successfully!")


        





#APPOINTMENT FUNCTIONS



# Function to book an appointment
def book_appointment():
    print('(Time must be entered in 24 hour format)\n')
    ID = input("Enter patient's ID: ")
    with open('patients.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if str(ID) == str(rec[0]) :
                break
        else:
            print("Patient does not exist!")
            return
    
    dname = input("Enter doctor's name: ")
    with open('doctors.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if rec[1] == dname.title():
                break
        else:
            print("Doctor does not exist!")
            return
    
    date = input("Enter appointment date (DD/MM/YYYY): ")
    date = datetime.strptime(date,'%d/%m/%Y').date()

    time = input("Enter appointment time: ")
    time = datetime.strptime(time,'%H:%M').time()
    
    with open('doctors.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if rec[1] == dname.title():
                start = datetime.strptime(rec[5],'%H:%M:%S').time()
                end = datetime.strptime(rec[6],'%H:%M:%S').time()
                if (time.hour, time.minute) >= (start.hour, start.minute) and (time.hour, time.minute)<= (end.hour - 1, end.minute):

                    with open('appointments.csv', 'a', newline='') as f:
                        writer = csv.writer(f)
                        writer.writerow([ID, dname, date, time])

                    print("Appointment booked successfully!")
                    return

                else:
                    print("Doctor is unavailable at that time!")
                    return

# Function to check appointment status
def check_appointment():
    ID = input("Enter patient's ID: ")

    with open('patients.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if ID == rec[0] :
                break
        else:
            print("Patient does not exist!")
            return

    with open('appointments.csv', 'r') as f:
        cr = csv.reader(f)
        for i in cr:
            if i[0] == ID:
                break
        else:
            print("No appointment found!")
            return

        f.seek(0)
        for rec in cr:
                    
            if rec[0] == ID:
                print("\nAppointment found!")
                print("Doctor:", rec[1])
                print("Date:", rec[2])
                print("Time:", rec[3])
                    
                



#Function to cancel an appointment                 
def cancel_appointment():
    ID = input("Enter patient's ID: ")

    with open('patients.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if ID == rec[0]:
                break
        else:
            print("Patient does not exist!")
            return

                
    dname = input("Enter doctor's name:")
    with open('doctors.csv') as g:
        r = csv.reader(g)
        for i in r:
            if i[1]==dname.title():
                break
        else:
            print('Doctor does not exist!')
            return
                        

    with open('appointments.csv', 'r') as h:
        cr = csv.reader(h)
        for rec in cr:
            if rec[0] == ID:
                break                        
        else:
            print("No appointment found!")
            return

        l=[]
        h.seek(0)
        for j in cr:
            if j[0]!= ID:
                l.append(j)

    with open('appointments.csv', 'w',newline='') as h:
        cw=csv.writer(h)
        for i in l:
            cw.writerow(i)
    print('Appointment cancelled')

                    


#MEDICAL HISTORY FUNCTIONS


def add_med_history():
    pid = input("Enter patient's ID: ")
    with open('patients.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if pid == rec[0]:
                break
        else:
            print("Patient does not exist!")
            return

    adm_date = input("Enter admission date (DD/MM/YYYY): ")
    adm_date = datetime.strptime(adm_date,'%d/%m/%Y').date()
    
    dis_date = input("Enter discharge date (DD/MM/YYYY): ")
    if dis_date == '':
        pass
    else:
        dis_date = datetime.strptime(dis_date,'%d/%m/%Y').date()
    
    dia = input("Enter diagnosis: ")
    treat = input("Enter treatment: ")
    med = input("Enter medications: ")
    dname = input("Enter doctor's name: ")

    with open('doctors.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if rec[1] == dname.title():
                break
        else:
            print("Doctor does not exist!")
            return



    with open('medical_history.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([pid, adm_date, dis_date, dia, treat, med, dname.title()])

    print("Medical history added successfully!")




def view_med_history():
    pid = input("Enter patient's ID: ")

    with open('patients.csv', 'r') as f:
        reader = csv.reader(f)
        for rec in reader:
            if pid == rec[0]:
                break
        else:
            print("Patient does not exist!")
            return

    with open('medical_history.csv', 'r') as f:
        reader = csv.reader(f)
        for i in reader:
            if i[0] == pid:
                break
        else:
            print("No medical history found!")
            return
        
        f.seek(0)
        for rec in reader:        
            if rec[0] == pid:
                print("\nAdmission Date:", rec[1])
                print("Discharge Date:", rec[2])
                print("Diagnosis:", rec[3])
                print("Treatment:", rec[4])
                print("Medications:", rec[5])
                print("Doctor:", rec[6])
        

    
        

           


# Main menu
def main():
    while True:
        try:
       


            print()
            print("|------------------------------------------------------------------------------|")
            print("|                                                                              |")
            print("|                         1. Register Patient                                  |")
            print("|                                                                              |")
            print("|                         2. Search Patient                                    |")
            print("|                                                                              |")
            print("|                         3. Update Patient                                    |")
            print("|                                                                              |")
            print("|                         4. Delete Patient                                    |")
            print("|                                                                              |")
            print("|                         5. Display All Patients                              |")
            print("|                                                                              |")
            print("|                         6. Register Doctor                                   |")
            print("|                                                                              |")
            print("|                         7. Search Doctor                                     |")
            print("|                                                                              |")
            print("|                         8. Update Doctor                                     |")
            print("|                                                                              |")
            print("|                         9. Delete Doctor                                     |")
            print("|                                                                              |")
            print("|                        10. Display All Doctors                               |")
            print("|                                                                              |")
            print("|                        11. Book Appointment                                  |")
            print("|                                                                              |")
            print("|                        12. Check Appointment Status                          |")
            print("|                                                                              |")
            print("|                        13. Cancel Appointment                                |")
            print("|                                                                              |")
            print("|                        14. Add Medical History                               |")
            print("|                                                                              |")
            print("|                        15. View Medical History                              |")
            print("|                                                                              |")
            print("|                        16. EXIT                                              |")
            print("|                                                                              |")
            print("|------------------------------------------------------------------------------|")
            print()
            choice = input("Enter your choice: ")

            if choice == '1':
                register_patient()
            elif choice == '2':
                search_patient()
            elif choice == '3':
                update_patient()
            elif choice == '4':
                delete_patient()
            elif choice == '5':
                display_patient()
            elif choice == '6':
                register_doctor()
            elif choice == '7':
                search_doctor()
            elif choice == '8':
                update_doctor()
            elif choice == '9':
                delete_doctor()
            elif choice =='10':
                display_doctor()
            elif choice =='11':
                book_appointment()
            elif choice =='12':
                check_appointment()
            elif choice =='13':
                cancel_appointment()
            elif choice == '14':
                add_med_history()
            elif choice =='15':
                view_med_history()
            elif choice =='16':
                break
            else:
                print("Invalid choice. Please try again.")

        except:
            print("Some error has occurred!")







print("################################################################################")
print("|-------------------------------- 2024 - 2025 ---------------------------------|") 
print("|                                                                              |")
print("|                                   WELCOME                                    |")
print("|                                                                              |")
print("|                     RAJAGIRI CHRISTU JAYANTHI PUBLIC SCHOOL                  |")
print("|                                                                              |")
print("|************************* HOSPITAL MANAGEMENT SYSTEM *************************|")
print("|                                                                              |")
print("|********************************* MADE BY: ***********************************|")
print("|                                                                              |")
print("|************************** RYAN JOHN - CLASS XII A ***************************|")
print("|                                                                              |")
print("|************************** ATHUL SANU - CLASS XII C **************************|")
print("|                                                                              |")
print("|*********************** KEVIN PAUL VINJU - CLASS XII C ***********************|")
print("|                                                                              |")
print("|------------------------------------------------------------------------------|")
print("|                                                                              |")
print("|                         HOSPITAL MANAGEMENT SYSTEM                           |")
print("|                                                                              |")
print("|------------------------------------------------------------------------------|")
print("################################################################################")







main()
