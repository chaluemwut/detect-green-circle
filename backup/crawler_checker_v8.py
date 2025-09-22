import schedule, time, datetime, requests, json
import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import mysql.connector
from datetime import date

SCOPES = ["https://www.googleapis.com/auth/drive"]

# The ID and range of a sample spreadsheet.
SAMPLE_SPREADSHEET_ID = "1o_isDDVOqVGRP0WdrqOZ2ncOjuceepkfLWCI2fZR4Ec"
SAMPLE_RANGE_NAME = "Sheet1!A:E"
token = 'bQKQyQRJxWFqaJHSpN3hkUX2NAwrVjdOPMKOGcrWKcZ'

main_list = []

lst_holiday = []

def load_holiday_data():
   today = date.today()
   if len(lst_holiday) == 0:      
      url = f"https://apigw1.bot.or.th/bot/public/financial-institutions-holidays/?year={today.year}"
      headers = {
                  'X-IBM-Client-Id': '98cfa951-2cb9-40b1-89a6-c9194564438b',
                  'content-type': 'application/json'
      }
      response = requests.get(url,headers=headers)
      data = response.text
      parse_json = json.loads(data)
      for data in parse_json['result']['data']:
         arr_date = data['Date'].split('-')
         lst_holiday.append(date(int(arr_date[0]), int(arr_date[1]), int(arr_date[2])))

load_holiday_data()

def load_data_gsheet():
  """Shows basic usage of the Sheets API.
  Prints values from a sample spreadsheet.
  """
  creds = None
  # The file token.json stores the user's access and refresh tokens, and is
  # created automatically when the authorization flow completes for the first
  # time.
  if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
  # If there are no (valid) credentials available, let the user log in.
  if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
      creds.refresh(Request())
    else:
      flow = InstalledAppFlow.from_client_secrets_file(
          "credentials.json", SCOPES
      )
      creds = flow.run_local_server(port=0)
    # Save the credentials for the next run
    with open("token.json", "w") as token:
      token.write(creds.to_json())

  try:
    service = build("sheets", "v4", credentials=creds)

    # Call the Sheets API
    sheet = service.spreadsheets()
    result = (
        sheet.values()
        .get(spreadsheetId=SAMPLE_SPREADSHEET_ID, range=SAMPLE_RANGE_NAME)
        .execute()
    )
    values = result.get("values", [])
    raw_values = [x for x in values if len(x) >= 4 and x[2] != '' and x[1] == 'check']
    main_list.clear()
    main_list.extend(raw_values)
    print('raw', raw_values)
  except HttpError as err:
    print(err)

def check_db(table_name):
   print("Start process")
   try:
      mydb = mysql.connector.connect(
               host="ideatrade.serveftp.net",
               user="Chaluemwut@off",
               password="NpokG70]*APxXICy",
               port=51410,
               database="db_ideatrade")
      mycursor = mydb.cursor(buffered=True)
      sql = f"""SELECT count(1)
from information_schema.tables 
where TABLE_SCHEMA = 'db_ideatrade'
      AND TABLE_NAME = '{table_name}'
      and date(UPDATE_TIME) = date(now())
                       """
    #   print(sql)
      mycursor.execute(sql)
      row = mycursor.fetchone()
      return row[0] == 1
   except Exception as e:
      print('Error 2', e)
      return False

def check_holiday():
   return date.today() in lst_holiday 

def linenotify(message=' ', file_name=None):
  url = 'https://notify-api.line.me/api/notify'
  data = {'message': message}
  headers = {'Authorization':'Bearer ' + token}
  session = requests.Session()
  if(file_name == None):
    session_post = session.post(url, headers=headers, data=data)
  else:
    img = {'imageFile': open(file_name,'rb')}
    session_post = session.post(url, headers=headers, files=img, data=data)
  send_telegram(message)


def update_gsheet_status(table_name, status):
  creds = None
  if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
  # If there are no (valid) credentials available, let the user log in.
  if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
      creds.refresh(Request())
    else:
      flow = InstalledAppFlow.from_client_secrets_file(
          "credentials.json", SCOPES
      )
      creds = flow.run_local_server(port=0)
    # Save the credentials for the next run
    with open("token.json", "w") as token:
      token.write(creds.to_json())

  try:
    service = build("sheets", "v4", credentials=creds)

    # Call the Sheets API
    sheet = service.spreadsheets()
    result = (
        sheet.values()
        .get(spreadsheetId=SAMPLE_SPREADSHEET_ID, range=SAMPLE_RANGE_NAME)
        .execute()
    )
    values = result.get("values", [])
    raw_values = [x[0] for x in values]
    row_index = raw_values.index(table_name)
    body = {
        'values': [[status]], 
        'majorDimension': 'ROWS'
    }
    response_date = service.spreadsheets().values().update(
          spreadsheetId=SAMPLE_SPREADSHEET_ID,
          valueInputOption='RAW',
          range=f'Sheet1!E{row_index+1}',
          body=body).execute()
    print(response_date)
  except HttpError as err:
    print(err)

def date_to_number(str_date):
   if str_date == 'monday':
      return 0
   elif str_date == 'tuesday':
      return 1
   elif str_date == 'wednesday':
      return 2
   elif str_date == 'thursday':
      return 3
   elif str_date == 'friday':
      return 4
   elif str_date == 'saturday':
      return 5
   elif str_date == 'sunday':
      return 6

def execute_check_crawler_data(time):
    if check_holiday():
       return

    check_list = [x for x in main_list if f"{x[2]}:00" == time]
    insert_list = []
    not_insert_list = [] 
    for x in check_list:
        date_execute = x[3]
        current_date =  datetime.datetime.now()
        str_day =  current_date.strftime("%A").lower()
        # if date_execute == 'monday-friday':
        #     if str_day == 'saturday' or str_day == 'sunday' or check_holiday():
        #         continue
        #     is_insert = check_db(x[0])
        #     if is_insert:
        #         insert_list.append(x[0])
        #         update_gsheet_status(x[0], 'Insert')
        #     else:
        #         not_insert_list.append(x[0])
        #         update_gsheet_status(x[0], 'Not Insert')
        if date_execute.find('-') != -1:
           date_execute_arr = date_execute.split('-')
           date_number = current_date.weekday()
           start_date_num = date_to_number(date_execute_arr[0])
           end_date_num = date_to_number(date_execute_arr[1])
           if date_number >= start_date_num and date_number <= end_date_num:
              is_insert = check_db(x[0])
              if is_insert:
                insert_list.append(x[0])
                update_gsheet_status(x[0], 'Insert')
              else:
                not_insert_list.append(x[0])
                update_gsheet_status(x[0], 'Not Insert')
        elif date_execute == str_day:
            is_insert = check_db(x[0])
            if is_insert:
                insert_list.append(x[0])
                update_gsheet_status(x[0], 'Insert')
            else:
                not_insert_list.append(x[0])
                update_gsheet_status(x[0], 'Not Insert')
    
    if len(insert_list) > 0:
        str_ins = f'Insert '+'\n'+',\n'.join(insert_list)
        linenotify(str_ins)

    if len(not_insert_list) > 0:
        str_not_ins = f'Not insert '+'\n'+',\n'.join(not_insert_list)
        linenotify(str_not_ins)

def send_telegram(message):
    try:
        url = 'https://api.telegram.org/bot7371546384:AAFk4i8IN0EkJlOBrxCjzpBEJPAY01wElnk/'
        method = "sendMessage"
        # params = {'chat_id': "-4754684895"}
        params = {'chat_id': "-1002287804339", "text": message}
        # files = {'photo': file_opened}
        resp = requests.post(url+method, params)
        print(resp)
        return resp
    except Exception as e:
        print('error', e)

if __name__ == '__main__':
   print('Script start....')
   while True:
      try:
         schedule.run_pending()
         time.sleep(1)
         current_time = datetime.datetime.now().strftime('%H:%M:%S')
         if current_time == '07:00:01':
            load_data_gsheet()
         else:
            execute_check_crawler_data(current_time)
      except Exception as e:
         print('error', e)
