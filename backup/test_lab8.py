from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials

SCOPES = ["https://www.googleapis.com/auth/drive"]
creds = Credentials.from_service_account_file("pi-project-422907-574a851b0d77.json", scopes=SCOPES)
drive_service = build("drive", "v3", credentials=creds)

# List all files owned by the service account
results = drive_service.files().list(
    pageSize=100,
    fields="files(id, name)"
).execute()

for f in results.get("files", []):
    print("Deleting:", f["name"])
    drive_service.files().delete(fileId=f["id"]).execute()