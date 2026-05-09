import firebase_admin
from firebase_admin import credentials, messaging

cred = credentials.Certificate(
    "app/firebase/quickhire-firebase.json"
)

firebase_admin.initialize_app(cred)