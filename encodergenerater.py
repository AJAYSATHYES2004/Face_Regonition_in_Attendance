import cv2
import face_recognition
import pickle

import os
import firebase_admin
from firebase_admin import credentials
from firebase_admin import db
from firebase_admin import storage

# Initialize Firebase Admin SDK
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred, {
    'databaseURL': "https://face-attendance-realtime-ea217-default-rtdb.firebaseio.com/",
    'storageBucket': "face-attendance-realtime-ea217.appspot.com"  # Correct bucket name
})

#  Importing student images
folderPath = 'Images'
pathList = os.listdir(folderPath)
print(pathList)
imgList = []
studentIds = []
for path in pathList:
    imgList.append(cv2.imread(os.path.join(folderPath, path)))
    studentIds.append(os.path.splitext(path)[0])

    fileName = f'{folderPath}/{path}'
    bucket = storage.bucket()
    blob = bucket.blob(fileName)
    blob.upload_from_filename(fileName)


    # print(path)
    # print(os.path.splitext(path)[0])
print(studentIds)


def findEncodings(imagesList):
    encodeList = []
    for img in imagesList:
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Get all face encodings from the image
        encodings = face_recognition.face_encodings(img_rgb)
        
        # Ensure the image contains at least one face encoding
        if len(encodings) > 0:
            # Use the first face encoding (if there are multiple faces, pick the first one)
            encodeList.append(encodings[0])
        else:
            print("Warning: No faces found in this image. Skipping...")

    return encodeList



print("Encoding Started ...")
encodeListKnown = findEncodings(imgList)
encodeListKnownWithIds = [encodeListKnown, studentIds]
print("Encoding Complete")

file = open("EncodeFile.p", 'wb')
pickle.dump(encodeListKnownWithIds, file)
file.close()
print("File Saved")