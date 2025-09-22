import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import gspread

from convert_pdf_to_image2 import covert_pdf_to_image
from crop_image_from_pdf2 import crop_image
from extract_graph_from_image2 import main_extract
from merg_csv2 import merg_csv 
import time

SCOPES = ["https://www.googleapis.com/auth/drive"]

class AddToGoogleSheet:
    
    gsheet_map = [
        # {"pdf":"2.Brandes Global Value Fund.pdf",
        #  "gsheet_id": "1SobqGr2mt1TxSTcDizxi2J33rN0TKE99jK2Tr7bp7oY"},
        # {"pdf": "3.MFS Meridian Contrarian Value Fund (MFCVI1U).pdf",
        #  "gsheet_id":"1C3BpC71tkXYVK3KoQw2lAr0eZOHVpsjXNcrdT6K36Yc"
        #  },
        # {"pdf": "4.Oakmark Fund (OAKMX).pdf",
        #  "gsheet_id":"1uA976G7wBjh7KDnqdNIQkjGOhtmk9Vem_B4nj6tHMdk"
        #  },
        # {"pdf": "5.Putnam Large Cap Value Fund (PEYAX_PEIYX).pdf",
        #  "gsheet_id": "1XcTYn7fC2sCl_zHTzYRJrGmBXCprguK5BpHA1In76tw"
        #  },
        # {"pdf":"6.Fundsmith Equity Fund.pdf",
        #  "gsheet_id":"18SqLAnsaPpvcz0rEBgc57MKwXrJv_N7nT-gFtIDdH_M"}, -> error at 6
        # {"pdf": "7.Lazard Global Quality Growth Fund.pdf",
        #  "gsheet_id":"1jSTX9dh_mg03G-zVya0E15tcf1AqtJ97DBM5llg0IzU"
        #  },
        #ok
        # {"pdf": "9.Vanguard Dividend Growth Fund (VDIGX)-3.pdf",
        #  "gsheet_id":"1LlKaa6IIBkBFIPPO8G9_ZE45m285OKXTmVN0_EzZkCs"
        #  },
        # ok
        # {"pdf":"11. Oakmark Global Select Fund (OAKWX).pdf",
        #  "gsheet_id":"1LnApCbl7Djj1t9cVi6vgOTWAsZnF9hYXeKZty6ajo3M"},
        # # large
        # {"pdf":"16. VanEck Morningstar Wide Moat ETF (MOAT).pdf",
        #  "gsheet_id":"1JWc4C1GF5Bd4R4ul3cFwYZx9NhFaNRGp1InSUSq-hRo"},
        # ok
        # {"pdf":"19.JPMorgan Large Cap Value Fund (JLVMX).pdf",
        #  "gsheet_id":"1nD9pwo4H--HbOWw7s7OMxybRNjkqBuEyP_ygecQz9-w"},        
        {"pdf": "20.Goldman Sachs GQG Partners International Opportunities (GSINX).pdf",
         "gsheet_id":"1k8BbRbjGRupfqLcCzGwPSwxX08S_Y1jwsgPbnK-KiR0"},
        {"pdf":"21.Champlain Mid Cap Fund.pdf",
         "gsheet_id":"1-oYImG_QmLiK3q6bPHqq1JADZZwhX5S-gbviChBdyw8"},
        {"pdf":"22.Champlain Small Company Fund.pdf",
         "gsheet_id":"1sKJ-uiXLBpamlAdJEEHeXCnZSmHeMMe7mih7vHLUJ_s"},
        {"pdf":"23.Fidelity Series Large Cap Growth Index Fund.pdf",
         "gsheet_id":"1VDpcDcH31hGN4PEUazquEXEBrI6MFSxc8F-SFNt57ug"},
        {"pdf":"24.Loomis Sayles Growth Fund.pdf",
         "gsheet_id":"1IkMjlp7BgHiy1HdKfyo_NmN-UsPFS2XYW_kXntTkGeQ"
         },
        {"pdf":"25.Morgan Stanley Institutional Fund, Inc. Growth Portfolio.pdf",
         "gsheet_id":"1MGKom7ZcWtC5LPQZPf2rM-mDH1wa4jboTJYONw4mwlY"},
        {"pdf": "26.PrimeCap Odyssey Aggressive Growth Fund.pdf",
         "gsheet_id":"1vW1jwS_t3SeDnqJTL8lRvx6Azow-lnz31pctEJf3EVI"},
        {"pdf":"27.Principal Blue Chip Fund.pdf",
         "gsheet_id":"1iKmMkHW1npFX_AVR8bQkOVnEMzyPvBPOLGUG7oyaQTY"},
        {"pdf":"28.Principal MidCap Fund.pdf",
         "gsheet_id":"18VGX45L2_l8uuOG0c9UEc33s3hGj_NgCLjXM2kEQNhw"
         },
        {"pdf": "31.Vanguard Growth Index Fund (VIGAX).pdf",
         "gsheet_id": "1iNKIyxhMEmDzFxHd-6NaqlyYv34twGSKPLP_dw-Fk_w"
         },
        {"pdf": "37. Vanguard Small Cap Growth Index Fund (VSGAX).pdf",
         "gsheet_id":"153BseYjUmNf8aAj8N3gBmg6bSZ6CMQ08Ojno7Ib4Fd0"
         }
        ]
    
    def __init__(self):
        from google.oauth2.service_account import Credentials
        from googleapiclient.discovery import build
        # SERVICE_ACCOUNT_FILE = "pi-project-422907-574a851b0d77.json"
        SERVICE_ACCOUNT_FILE = "pi-project-422907-91f0ee638896.json"
        SCOPES = ["https://www.googleapis.com/auth/spreadsheets",
                "https://www.googleapis.com/auth/drive"]
        creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
        self.creds = creds
        self.client = gspread.authorize(self.creds)
    
    def create_new_file(self, file_name):
        gc = self.client.open_by_url('https://drive.google.com/drive/u/0/folders/1oyAgFnfT3BAu_xChLeNP-JE3O5bzScUK')
        print(gc)
        sh = gc.create('A new spreadsheet')
        print(sh)
        # spreadsheet = self.client.create(file_name)
        # spreadsheet.share("chaluemwut@gmail.com", perm_type="user", role="writer")
        # print(spreadsheet)
        
    def create_new_tab(self, name):
        spreadsheet = self.client.open_by_key(self.gsheet_id)  # or client.open_by_key("SHEET_ID")
        # --- Create a new tab (worksheet) ---
        worksheet = spreadsheet.add_worksheet(title=name, rows="100", cols="20")
        return worksheet
    
    def add(self, df):
        set_col = set(df['stock_name'])
        for name in set_col:
            worksheet = self.create_new_tab(name)
            new_df = df[df['stock_name'] == name]
            new_df = new_df[['date', 'position']]
            time.sleep(5)
            worksheet.update([new_df.columns.values.tolist()] + new_df.values.tolist())
        time.sleep(60)
        print('sheet done')

    def count_files_recursively(self, directory_path):
        """Counts the total number of files in a directory and its subdirectories."""
        file_count = 0
        try:
            for root, _, files in os.walk(directory_path):
                file_count += len(files)
            return file_count
        except FileNotFoundError:
            print(f"Error: Directory not found at '{directory_path}'")
            return -1
        except Exception as e:
            print(f"An error occurred: {e}")
            return -1
        
    def delete_all_files_in_folder(self, folder_path):
        """
        Deletes all files within the specified folder.
        Subdirectories within the folder will remain untouched,
        but their contents will not be deleted by this function.
        """
        try:
            for filename in os.listdir(folder_path):
                file_path = os.path.join(folder_path, filename)
                if os.path.isfile(file_path):  # Check if it's a file, not a directory
                    os.remove(file_path)
            print(f"All files in '{folder_path}' have been deleted.")
        except OSError as e:
            print(f"Error deleting files in '{folder_path}': {e}")
         
    def add_all(self):
         for data in self.gsheet_map:
            try:
                print('start', data)
                self.gsheet_id = data['gsheet_id']
                pages = covert_pdf_to_image(data['pdf'])
                crop_image(pages)
                # page_main_size = self.count_files_recursively('image_final')+1
                # self.delete_all_files_in_folder('image_final')
                main_extract(pages-1)
                df = merg_csv()
                self.add(df)
                print('finish')
            except Exception as e:
                print('e', e)

    

if __name__ == '__main__':
    # import gspread
    # gc = gspread.oauth(credentials_filename='credentials.json')
    # sh = gc.open("Example spreadsheet")
    # print(sh.sheet1.get('A1'))
    obj = AddToGoogleSheet()
    obj.add_all()
    # obj.create_new_file('abcd')
    # obj.add()