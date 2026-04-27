import json
from pathlib import Path

script_path = Path(__file__)
script_dir = script_path.parent
json_file = script_dir / 'database.json'

def load_file(filename = json_file):
    with open(filename, 'r') as file:
        return json.load(file)
    
def save_file(data, filename = json_file):
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)

def create_info(key, value):
    data = load_file()
    data[key] = value
    save_file(data)

def create_student(name, age, subject, color, song):
    data = load_file()
    if "students" in data.keys():
        new_num = len(data["students"]) + 1

        student = {
            "student_num" : new_num,
            "name" : name,
            "age" : age,
            "subject" : subject,
            "color" : color,
            "song" : song
        }

        data["students"].append(student)
    else:
        print("There is no 'students' key.")
    save_file(data)

def read_student():
    data = load_file()
    
    if "students" in data.keys():
        print("Reading students...")
        for student in data["students"]:
            print(student)
        print("\n")
    else:
        print("There is no 'students' key.")

def update_student(campus):
    data = load_file()

    if "students" in data.keys():
        for student in data["students"]:
            student["school"] = campus
    else:
        print("There is no 'students' key.")
    save_file(data)

def delete_student():
    data = load_file()
    
    if "students" in data.keys():
        data["students"] = [
            s for s in data["students"]
            if s["color"].lower not in ["red", "blue", "yellow"]
        ]
    else:
        print("There is no 'students' key.")
    save_file(data)

def main():
    create_info("students", [])
    create_student("Joshua", 14, "Math", "green", "Supernatural")
    create_student("Markchillee", 14, "Science", "white", "NOT CUTE ANYMORE")
    create_student("Lylee", 14, "Biology", "pink", "Toronto 2014")
    create_student("Herma", 13, "Earth Science", "purple", "Too Little, Too Late")
    create_student("RJ", 14, "Math 2", "yellow", "Pag-ibig")
    create_student("Zoe", 14, "Physics", "red", "Konsensya")
    create_student("Ziggy", 13, "Computer Science", "pink", "Deathcamp")

    read_student()
    update_student("CVisC in Cebu")
    delete_student()
    read_student()

main()
        