import firebase_admin
from firebase_admin import credentials, firestore
from typing import List, Dict

class UpworkFirebaseClient:
    def __init__(self, cred_json_path: str, collection: str = "upwork_jobs"):
        cred = credentials.Certificate(cred_json_path)
        firebase_admin.initialize_app(cred)
        self.db = firestore.client()
        self.collection = self.db.collection(collection)

    def save_jobs(self, jobs: List[Dict]):
        for job in jobs:
            self.collection.add(job)
    def get_jobs(self) -> List[Dict]:
        return [doc.to_dict() for doc in self.collection.stream()]  