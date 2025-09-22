import gspread
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

# --- Authenticate ---
scopes = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]
creds = Credentials.from_service_account_file("pi-project-422907-574a851b0d77.json", scopes=scopes)
client = gspread.authorize(creds)

# --- Create a new spreadsheet ---
spreadsheet = client.create("My New Spreadsheet")

print("Created:", spreadsheet.url)

# --- Move it into a specific folder ---
# Replace with your folder ID (from Google Drive URL: https://drive.google.com/drive/folders/<FOLDER_ID>)
FOLDER_ID = "1oyAgFnfT3BAu_xChLeNP-JE3O5bzScUK"

drive_service = build("drive", "v3", credentials=creds)

# First, get the file's current parents
file_id = spreadsheet.id
file = drive_service.files().get(fileId=file_id, fields="parents").execute()
previous_parents = ",".join(file.get("parents"))

# Move the file into the new folder
file = drive_service.files().update(
    fileId=file_id,
    addParents=FOLDER_ID,
    removeParents=previous_parents,
    fields="id, parents"
).execute()

print(f"Spreadsheet moved to folder {FOLDER_ID}")
