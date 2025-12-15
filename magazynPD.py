import streamlit as st

# --- Konfiguracja Aplikacji ---
st.set_page_config(page_title="Prosty Magazyn", layout="centered")
st.title("📦 Prosty Magazyn")
st.markdown("Aplikacja do zarządzania towarami (Dodaj/Usuń) z wykorzystaniem list w sesji Streamlit.")

# --- Inicjalizacja Magazynu (Lista) ---
# Używamy st.session_state do przechowywania listy towarów.
# Dzięki temu dane są zachowywane podczas interakcji użytkownika.
if 'towary' not in st.session_state:
    st.session_state['towary'] = ["Laptop", "Monitory", "Klawiatura"]

# --- Funkcje Zarządzające ---

def dodaj_towar(nazwa):
    """Dodaje towar do listy (zapisanej w session_state)."""
    if nazwa and nazwa not in st.session_state['towary']:
        st.session_state['towary'].append(nazwa)
        st.success(f"Dodano: **{nazwa}**")
    elif nazwa in st.session_state['towary']:
        st.warning(f"Towar **{nazwa}** już jest w magazynie!")

def usun_towar(nazwa):
    """Usuwa towar z listy (zapisanej w session_state)."""
    try:
        st.session_state['towary'].remove(nazwa)
        st.success(f"Usunięto: **{nazwa}**")
    except ValueError:
        st.error(f"Błąd: Towar **{nazwa}** nie został znaleziony w magazynie.")

# --- Interfejs Użytkownika (Streamlit) ---

# 1. Dodawanie Towaru
st.header("➕ Dodaj Nowy Towar")
with st.form(key='dodawanie_form', clear_on_submit=True):
    nowy_towar = st.text_input("Nazwa Towaru:", key='input_dodaj')
    przycisk_dodaj = st.form_submit_button("Dodaj do Magazynu")

    if przycisk_dodaj and nowy_towar:
        # Usuwamy ewentualne białe znaki i normalizujemy wielkość liter dla lepszej kontroli
        towar_do_dodania = nowy_towar.strip()
        dodaj_towar(towar_do_dodania)
    elif przycisk_dodaj and not nowy_towar:
        st.warning("Proszę wpisać nazwę towaru.")


st.markdown("---")

# 2. Wyświetlanie Stanu Magazynu
st.header("📋 Aktualny Stan Magazynu")
if st.session_state['towary']:
    # Używamy st.dataframe do ładnego wyświetlenia listy
    towary_df = {"Lp.": list(range(1, len(st.session_state['towary']) + 1)),
                 "Nazwa Towaru": st.session_state['towary']}
    st.dataframe(towary_df, use_container_width=True, hide_index=True)
else:
    st.info("Magazyn jest pusty.")

st.markdown("---")

# 3. Usuwanie Towaru
st.header("➖ Usuń Towar")

if st.session_state['towary']:
    # Lista rozwijana do wyboru towaru do usunięcia
    towar_do_usuniecia = st.selectbox(
        "Wybierz Towar do Usunięcia:",
        st.session_state['towary'],
        key='select_usun'
    )
    przycisk_usun = st.button("Usuń z Magazynu")

    if przycisk_usun and towar_do_usuniecia:
        usun_towar(towar_do_usuniecia)
        # Aby wymusić odświeżenie widoku (np. zniknięcie wybranego elementu)
        st.experimental_rerun()
else:
    st.info("Brak towarów do usunięcia.")
