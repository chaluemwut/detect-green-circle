from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials

# --- Authenticate with service account ---
SCOPES = [
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/spreadsheets"
]
creds = Credentials.from_service_account_file("pi-project-422907-574a851b0d77.json", scopes=SCOPES)

# Drive API (for creating files)
drive_service = build("drive", "v3", credentials=creds)

file_metadata = {
    "name": "My New Spreadsheet",
    "mimeType": "application/vnd.google-apps.spreadsheet",
    "parents": ["1oyAgFnfT3BAu_xChLeNP-JE3O5bzScUK"]
}

new_file = drive_service.files().create(
    body=file_metadata,
    fields="id, webViewLink"
).execute()

print("Created:", new_file["webViewLink"])

# results = drive_service.files().list(pageSize=100, fields="files(id, name)").execute()
# for f in results["files"]:
#     print("Deleting", f["name"])
#     drive_service.files().delete(fileId=f["id"]).execute()
    
# Create new spreadsheet file
# file_metadata = {
#     "name": "My New Spreadsheet",
#     "mimeType": "application/vnd.google-apps.spreadsheet"
# }
# new_file = drive_service.files().create(
#     body=file_metadata,
#     fields="id, webViewLink"
# ).execute()

# spreadsheet_id = new_file["id"]
# print("Created Spreadsheet:", new_file["webViewLink"])
