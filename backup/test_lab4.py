
def process():
    import gspread
    from googleapiclient.discovery import build
    from google.oauth2.service_account import Credentials

    # Define the scope for both Sheets and Drive API
    SCOPES = [
        'https://www.googleapis.com/auth/spreadsheets',
        'https://www.googleapis.com/auth/drive'
    ]

    # Load credentials from your service account key file
    creds = Credentials.from_service_account_file('pi-project-422907-574a851b0d77.json', scopes=SCOPES)

    # Authorize gspread client
    client = gspread.authorize(creds)

    # Build Drive API service
    drive_service = build('drive', 'v3', credentials=creds)

    folder_id = '1oyAgFnfT3BAu_xChLeNP-JE3O5bzScUK'  # Replace with your actual folder ID
    spreadsheet_name = 'My New Sheet in Folder'

    file_metadata = {
            'name': spreadsheet_name,
            'mimeType': 'application/vnd.google-apps.spreadsheet',
            'parents': [folder_id]
        }

    new_sheet_file = drive_service.files().create(body=file_metadata, fields='id').execute()
    sheet_id = new_sheet_file.get('id')
    sh = client.open_by_id(sheet_id)
    print(f"Spreadsheet '{spreadsheet_name}' created in folder with ID: {sheet_id}")

process()