from flask import Flask, request, jsonify
from flask_cors import CORS
from deepface import DeepFace
import base64
import cv2
import numpy as np
import os
import datetime
import csv

app = Flask(__name__)
CORS(app)

# Create folders if they don't exist
if not os.path.exists("employees"):
    os.makedirs("employees")

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    name = data['name']
    emp_id = data['id']
    photo = data['photo'].split(",")[1]

    image_data = base64.b64decode(photo)
    npimg = np.frombuffer(image_data, np.uint8)
    img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

    # Save as ID_Name.jpg
    filename = f"employees/{emp_id}_{name}.jpg"
    cv2.imwrite(filename, img)
    return jsonify({"message": f"Registered {name} successfully!"})

@app.route('/attendance', methods=['POST'])
def attendance():
    try:
        data = request.json
        emp_id = data['id']
        photo_data = data['photo'].split(",")[1]

        # 1. Save the "Live" photo temporarily to compare it
        live_photo_path = "temp_live.jpg"
        with open(live_photo_path, "wb") as f:
            f.write(base64.b64decode(photo_data))

        # 2. Find the registered photo for this ID
        registered_photo = None
        for file in os.listdir("employees"):
            if file.startswith(f"{emp_id}_"):
                registered_photo = f"employees/{file}"
                break

        if not registered_photo:
            return jsonify({"message": "Employee ID not found!"})

     
        result = DeepFace.verify(img1_path = live_photo_path, img2_path = registered_photo)

        if result["verified"]:
            # 4. Log to CSV (Your "Big Data" part)
            now = datetime.datetime.now()
            timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
            with open('attendance_log.csv', mode='a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([emp_id, timestamp, "Present"])
            
            return jsonify({"message": f"Match Found! Attendance marked at {timestamp}"})
        else:
            return jsonify({"message": "Face does not match this ID!"})

    except Exception as e:
        print(e)
        return jsonify({"message": "Error: Could not detect face clearly."})

if __name__ == '__main__':
    app.run(debug=True)

# Add 'enforce_detection=False' so it doesn't crash if the light is bad
result = DeepFace.verify(
    img1_path = live_photo_path, 
    img2_path = registered_photo, 
    enforce_detection = False
)