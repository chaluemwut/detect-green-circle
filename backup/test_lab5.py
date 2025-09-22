import gspread
from google.oauth2.service_account import Credentials

# --- Authenticate with service account ---
scopes = ["https://www.googleapis.com/auth/spreadsheets",
          "https://www.googleapis.com/auth/drive"]

creds = Credentials.from_service_account_file(
    "pi-project-422907-574a851b0d77.json", scopes=scopes
)
client = gspread.authorize(creds)

# --- Create a new Google Sheet ---
spreadsheet = client.create("My New Spreadsheet")

print("Created:", spreadsheet.url)

# --- Optional: Share it with your Google account so you can see it in Drive ---
spreadsheet.share("your_email@gmail.com", perm_type="user", role="writer")