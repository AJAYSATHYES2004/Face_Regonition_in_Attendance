import firebase_admin
from firebase_admin import credentials
from firebase_admin import db

cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred, {
    'databaseURL': "https://face-attendance-realtime-ea217-default-rtdb.firebaseio.com/"
})

ref = db.reference('Students')


# Data to be updated in the database
data = {
    "22CA0701": {
        "NAME": "ABDUL AJIS N",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0702": {
        "NAME": "ABDUL WADOOD M",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0703": {
        "NAME": "ABINAYA SARASWATHI P",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0704": {
        "NAME": "AJAY SATHYESH M",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0705": {
        "NAME": "AKASH R",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0706": {
        "NAME": "ALMUBIN A",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0707": {
        "NAME": "AMOUSE NIJANTHAN J",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0708": {
        "NAME": "ARSHATH SAHIB S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0709": {
        "NAME": "ARUND TAMILSELVAN V",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0710": {
        "NAME": "AZARUDEEN A",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0711": {
        "NAME": "BADHMAN K",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0713": {
        "NAME": "BARANIDHARAN B",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0714": {
        "NAME": "BHARATH RAJ K",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0715": {
        "NAME": "BOOBESH S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0716": {
        "NAME": "DARUN VASU D",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0717": {
        "NAME": "DEIVENDRAN N",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0718": {
        "NAME": "DEVAKUMAR A",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0719": {
        "NAME": "DHARANI S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0720": {
        "NAME": "FAIZA T",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0721": {
        "NAME": "HARINI R",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0722": {
        "NAME": "HARISH V",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0723": {
        "NAME": "HARISH E",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0724": {
        "NAME": "IYYANAR S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0725": {
        "NAME": "JAYARAMAN S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0726": {
        "NAME": "JAYASEELAN R",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0727": {
        "NAME": "KARTHICK G",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0728": {
        "NAME": "KAVIARASU A S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0729": {
        "NAME": "LATHEFA S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0730": {
        "NAME": "MOHAAMED THAARIK S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0731": {
        "NAME": "MOHAMED FAIZAL A",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0732": {
        "NAME": "MOHAMED RIYAS S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0733": {
        "NAME": "MOHAMED USMAN A",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0734": {
        "NAME": "MOHAMMED JAVID N",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0735": {
        "NAME": "MOHAMMED KASIM BASHA T",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0736": {
        "NAME": "MONICA S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0737": {
        "NAME": "MUGILAN M",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0738": {
        "NAME": "NAVIN KUMAR S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0739": {
        "NAME": "NIVETHA K",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0740": {
        "NAME": "PRASANTH SIVAKUMAR ",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0741": {
        "NAME": "PRAVEENA V",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0742": {
        "NAME": "PREM KUMAR S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0743": {
        "NAME": "PRIYATHARSHINI P M",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0744": {
        "NAME": "RAGHURAMAN N",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0745": {
        "NAME": "RAGUNATH S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0746": {
        "NAME": "RAJI MOUHAMED M",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0747": {
        "NAME": "RAKSHANA S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0748": {
        "NAME": "RAMANATHAN N",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0749": {
        "NAME": "REENA S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0750": {
        "NAME": "RIBIN A B",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0752": {
        "NAME": "SAFIYA M",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0753": {
        "NAME": "SALAI GURUPRIYAN M",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0754": {
        "NAME": "SANGAMITHRA S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0755": {
        "NAME": "SARANYA S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0757": {
        "NAME": "SESHADRI E",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0758": {
        "NAME": "SHAANDHAL A",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0759": {
        "NAME": "SHALINI M",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0760": {
        "NAME": "SOMNATH C R",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0761": {
        "NAME": "SURIYA PRIYA S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0762": {
        "NAME": "TAMILSELVAN C",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0763": {
        "NAME": "THAHIR MUBEEN A",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0764": {
        "NAME": "THARUN S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0765": {
        "NAME": "THOWFEEZ S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0766": {
        "NAME": "VAIDEGI R",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0767": {
        "NAME": "VENKATESH S",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0768": {
        "NAME": "VISHNU T",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    },
    "22CA0769": {
        "NAME": "YUVARAJ P",
        "CLASS": "BCA",
        "starting_year": 2022,
        "total_attendance": 0,
        "year": 3,
        "last_attendance_time": "2022-12-11 00:54:34"
    }
}

# Update the database
for key, value in data.items():
    ref.child(key).set(value)
