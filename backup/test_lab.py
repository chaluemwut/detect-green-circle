from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def create_google_sheet(title, credentials_file):
    """Creates a new Google Sheet spreadsheet.

    Args:
        title (str): The title of the new spreadsheet.
        credentials_file (str): The path to your service account key JSON file.

    Returns:
        str: The ID of the newly created spreadsheet, or None if an error occurred.
    """
    SCOPES = ["https://www.googleapis.com/auth/drive"]
    creds = service_account.Credentials.from_service_account_file(credentials_file, scopes=SCOPES)

    try:
        service = build('sheets', 'v4', credentials=creds)
        spreadsheet_body = {
            'properties': {'title': title}
        }
        spreadsheet = service.spreadsheets().create(body=spreadsheet_body, fields='spreadsheetId').execute()
        print(f"Spreadsheet created with ID: {spreadsheet.get('spreadsheetId')}")
        return spreadsheet.get('spreadsheetId')

    except HttpError as error:
        print(f"An error occurred: {error}")
        return None

if __name__ == '__main__':
    # Replace 'path/to/your/service_account_key.json' with the actual path
    # and 'My New Spreadsheet' with your desired title.
    create_google_sheet('My New Spreadsheet', 'D:/pi/detect-green-circle/pi-project-422907-91f0ee638896.json')