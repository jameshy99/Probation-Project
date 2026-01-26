import csv
import random

def readData(file):
    data = []
    with open(file, newline='', encoding = "utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if row:
                data.append(row[0])
    return data

def generateOffenders(male, female, surnames):
    #Names and Gender
    maleNames = readData(male)
    femaleNames = readData(female)
    lastNames = readData(surnames)

    data = []


    for i in range(4000):
        gender = random.randint(1,2)
        if gender == 1:
            gender = "Male"
        else:
            gender = "Female"

        if gender == "Male":
            firstNameNum = random.randint(0,999)
            firstName = maleNames[firstNameNum]
        else:
            firstNameNum = random.randint(0, 999)
            firstName = femaleNames[firstNameNum]

        surnameNum = random.randint(0,999)
        surname = lastNames[surnameNum]
        fullName = (firstName + " " + surname)

    #Addresses
        houseNumber = random.randint(1, 50)
        streetNouns = ["Birch", "Oak", "Spruce", "Fir", "Sycamore", "Beech", "Hawthorn","Nightingale","Nicholas"]
        streetEndings = ["Street", "Close", "Terrace", "Square", "Place"]
        streetNoun = random.choice(streetNouns)
        streetEnding = random.choice(streetEndings)
        address = (f"{houseNumber} {streetNoun} {streetEnding}")

    #Prisoner ID
        ids = []
        id = random.randint(10000000, 99999999)
        if id not in ids:
            ids.append(id)

    #Release Date: past

    #Housing Date: past or future

    #current location

        offenderData = (f"{fullName},  {gender}, {address}, {id}, {releaseDate}, {housingDate}")
        data.append(offenderData)
    writeData("fullNames.csv", data)

def writeData(file, rows):
    with open(file, "w", newline = "", encoding ="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow("Full Name, Gender, Address, Id, Release Date, HousingDate, hasPhoto")
        for offenderData in rows:
            writer.writerow([offenderData])

if __name__ == "__main__":

    male = "firstNameMale.csv"
    female = "firstNameFemale.csv"
    surnames = "surname.csv"

    generateOffenders(male, female, surnames)
