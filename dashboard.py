import streamlit as st
import pandas as pd

# Tytuł
st.title("📚 Analiza Rynku Książek")

try:
    # 1. Próba wczytania pliku
    df = pd.read_excel("ksiazki.xlsx", engine='openpyxl')
    st.success("✅ Udało się wczytać plik Excel!")

    # 2. Wyświetlenie nazw kolumn (żebyśmy widzieli czy jest 'Cena' czy 'Price')
    st.write("Dostępne kolumny:", list(df.columns))

    # 3. Podgląd danych (pierwsze 5 wierszy)
    st.subheader("Podgląd tabeli:")
    st.dataframe(df.head())

    # 4. Rysowanie wykresu (tylko jeśli mamy odpowiednie kolumny)
    # Sprawdzamy czy mamy kolumny (zależnie jak bot.py je nazwał)
    col_cena = 'Cena' if 'Cena' in df.columns else 'Price'
    col_tytul = 'Tytuł' if 'Tytuł' in df.columns else 'Title'

    if col_cena in df.columns:
        st.subheader(f"📊 Wykres cen ({col_cena})")
        # Rysujemy wykres
        st.bar_chart(df.set_index(col_tytul)[col_cena])
    else:
        st.error("⚠️ Nie znaleziono kolumny z ceną! Sprawdź nazwy kolumn powyżej.")

except Exception as e:
    # Jeśli coś wybuchnie, wyświetl błąd na ekranie zamiast czarnego tła
    st.error(f"❌ Wystąpił błąd: {e}")