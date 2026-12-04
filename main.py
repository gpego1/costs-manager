import pandas as pd
import gspread
from google.oauth2.service_account import Credentials
from gspread_dataframe import set_with_dataframe
from dotenv import load_dotenv
import os

def main():
    load_dotenv()

    nomes = []
    locations = []
    prices = []
    dates = []

    SCOPES = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

    while True:
        print("Bem vindo \n")
        print("=========================")

        res = input("Informe os dados (Nome, Localizacao, preco e data (YYYY-mm-DD) ): ").lower()

        if res == "sair":
            break

        data = res.strip().split(",")
        nomes.append(data[0])
        locations.append(data[1])
        prices.append(float(data[2]))
        dates.append(data[3])

    df = pd.DataFrame()
    df['Name'] = nomes
    df['Price'] = prices
    df['Location'] = locations
    df['Date'] = pd.to_date(dates)

    creds = Credentials.from_service_account_file(os.getenv("CREDENTIALS_FILE_PATH"), scopes=SCOPES)
    client = gspread.authorize(creds)

    sheet = client.open_by_key(os.getenv("SHEET_FILE_ID"))
    print("Fetching data...")

    ws = sheet.get_worksheet(0)
    set_with_dataframe(ws, df)
    data = ws.get_all_records()
    print("Saving data...")

    if data:
        print(data)



    df.to_csv('data.csv', index=True)




if __name__ == '__main__':
    main()

