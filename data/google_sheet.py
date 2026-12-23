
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
    Charge les données de Google Sheets
    en deux blocs pour tester la récupération
    des lignes au-delà de 1000.
    """

    client = get_google_client()

    sheet = client.open_by_key(SHEET_ID)

    worksheet = sheet.worksheet("Labo routine total")

    # =========================
    # DIAGNOSTIC
    # =========================

    st.write(
        "Nombre de lignes dans la grille :",
        worksheet.row_count
    )

    # =========================
    # PREMIER BLOC
    # =========================

    partie_1 = worksheet.get(
        "A1:ZZ1000"
    )

    # =========================
    # DEUXIEME BLOC
    # =========================

    partie_2 = worksheet.get(
        "A1001:ZZ1100"
    )

    # =========================
    # RESULTATS
    # =========================

    st.write(
        "Lignes récupérées partie 1 :",
        len(partie_1)
    )

    st.write(
        "Lignes récupérées partie 2 :",
        len(partie_2)
    )

    # =========================
    # ASSEMBLAGE
    # =========================

    all_values = partie_1 + partie_2

    st.write(
        "TOTAL DES LIGNES RECUPEREES :",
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
