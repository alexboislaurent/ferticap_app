
import streamlit as st
import gspread
from google.oauth2.service_account import Credentials


SHEET_ID = "178LJjutfRAO0cvw4aCJ2RClOuMWv1-I94X0FL8Lcs0c"

SCOPE = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def get_google_client():

    creds = Credentials.from_service_account_info(
        st.secrets["gcp_service_account"],
        scopes=SCOPE
    )

    return gspread.authorize(creds)


@st.cache_data(ttl=60)
def load_google_data():
    """
    Charge les données par blocs de 1000 lignes.
    Arrête la lecture lorsqu'un bloc est entièrement vide.
    """

    client = get_google_client()

    sheet = client.open_by_key(SHEET_ID)

    worksheet = sheet.worksheet("Labo routine total")

    all_values = []

    taille_bloc = 1000

    debut = 1

    while debut <= worksheet.row_count:

        fin = debut + taille_bloc - 1

        bloc = worksheet.get(
            f"A{debut}:ZZ{fin}"
        )

        # Arrêt si le bloc ne contient aucune donnée
        if not bloc or not any(
            str(cell).strip()
            for row in bloc
            for cell in row
        ):
            break

        all_values.extend(bloc)

        debut = fin + 1

    st.write(
        "Nombre de lignes récupérées :",
        len(all_values)
    )

    return all_values


@st.cache_data(ttl=60)
def load_rations_data():

    client = get_google_client()

    sheet = client.open_by_key(SHEET_ID)

    worksheet = sheet.worksheet("Rations")

    return worksheet.get_all_values()
