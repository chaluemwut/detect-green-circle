from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

SERVICE_ACCOUNT_FILE = "pi-project-422907-574a851b0d77.json"
SCOPES = ["https://www.googleapis.com/auth/spreadsheets",
          "https://www.googleapis.com/auth/drive"]

creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
service = build('sheets', 'v4', credentials=creds)

SPREADSHEET_ID = "1ni8kBD2XilSuZFfXd4ol9yOiMLGZ37ikPCnh_8Gcmps"

# Append rows
values = [
    ["2025-09-16 21:25", 25.4, "N3"],
    ["2025-09-16 21:30", 25.3, "Wake"],
]
body = {"values": values}
result = service.spreadsheets().values().append(
    spreadsheetId=SPREADSHEET_ID,
    range="Sheet1!A1",               # target sheet/range (A1 is start)
    valueInputOption="RAW",          # or "USER_ENTERED"
    insertDataOption="INSERT_ROWS",
    body=body
).execute()
print(f"{result.get('updates').get('updatedRows')} rows appended.")

# Update a range (overwrite)
update_values = [
    ["timestamp", "temp", "stage"],
    ["2025-09-16 21:35", 25.2, "N1"],
]
service.spreadsheets().values().update(
    spreadsheetId=SPREADSHEET_ID,
    range="Sheet1!A1",
    valueInputOption="RAW",
    body={"values": update_values}
).execute()
