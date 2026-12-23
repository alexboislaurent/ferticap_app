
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
    Charge toutes les données Google Sheets
    par blocs de 1000 lignes.
    """

    client = get_google_client()

    sheet = client.open_by_key(SHEET_ID)

    worksheet = sheet.worksheet("Labo routine total")

    total_rows = worksheet.row_count

    all_values = []

    taille_bloc = 1000

    # =========================
    # LECTURE PAR BLOCS
    # =========================

    for debut in range(1, total_rows + 1, taille_bloc):

        fin = min(
            debut + taille_bloc - 1,
            total_rows
        )

        bloc = worksheet.get(
            f"A{debut}:ZZ{fin}"
        )

        all_values.extend(bloc)

    st.write(
        "Total des lignes récupérées :",
        len(all_values)
    )

    return all_values


@st.cache_data(ttl=60)
def load_rations_data():
    """
    Charge les données de l'onglet Rations.
    """

    client = get_google_client()

    sheet = client.open_by_key(SHEET_ID)

    worksheet = sheet.worksheet("Rations")

    data = worksheet.get(
        f"A1:ZZ{worksheet.row_count}"
    )

    return data
