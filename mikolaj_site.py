%%writefile app.py
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

def rysuj_pokoj(ax, kolor_tla, liczba_sniegu):
    """Funkcja rysująca tło pokoju z kominkiem, choinką oraz oknem."""
    # 1. Ściany pokoju (wybrany kolor przez użytkownika)
    ax.set_facecolor(kolor_tla)

    # Podłoga (drewniane panele)
    podloga = patches.Rectangle((-10, -10), 20, 4, color='#8B5A2B', zorder=1)
    ax.add_patch(podloga)
    # Szczegółowe linie paneli podłogowych
    for y in range(-9, -6, 1):
        ax.plot([-10, 10], [y, y], color='#5C3A21', linewidth=1, zorder=1.2)
    for x in range(-9, 10, 2):
        ax.plot([x, x], [-10, -9], color='#5C3A21', linewidth=1, zorder=1.2)
        ax.plot([x + 1, x + 1], [-9, -8], color='#5C3A21', linewidth=1, zorder=1.2)
        ax.plot([x, x], [-8, -7], color='#5C3A21', linewidth=1, zorder=1.2)
        ax.plot([x + 1, x + 1], [-7, -6], color='#5C3A21', linewidth=1, zorder=1.2)

    # 2. Okno po lewej stronie
    okno_rama = patches.Rectangle((-8.5, 3.5), 4.5, 4.5, color='#3E2723', zorder=1.5)
    ax.add_patch(okno_rama)
    okno_szyba = patches.Rectangle((-8.2, 3.8), 3.9, 3.9, color='#0B1D3A', zorder=1.6)
    ax.add_patch(okno_szyba)

    # Stały seed dla elementów okna (gwiazdy i śnieg), aby nie ruszały się przy innych suwakach
    random.seed(100)
    # Gwiazdy za oknem
    for _ in range(6):
        gx = random.uniform(-8.0, -4.5)
        gy = random.uniform(4.0, 7.5)
        ax.plot(gx, gy, '*', color='#FFD700', markersize=random.uniform(3, 6), zorder=1.7)

    # Spadający śnieg za oknem (liczba kontrolowana suwakiem, położenie niezmienne przy zmianie innych parametrów)
    for _ in range(liczba_sniegu):
        sx = random.uniform(-8.1, -4.4)
        sy = random.uniform(3.9, 7.6)
        snag = patches.Circle((sx, sy), random.uniform(0.04, 0.09), color='white', zorder=1.7)
        ax.add_patch(snag)

    # Szprosy
    ax.plot([-6.25, -6.25], [3.8, 7.7], color='#3E2723', linewidth=3, zorder=1.8)
    ax.plot([-8.2, -4.3], [5.75, 5.75], color='#3E2723', linewidth=3, zorder=1.8)

    # 3. Ceglany kominek
    kominek_obudowa = patches.Rectangle((-4.5, -6), 5.0, 5.5, color='#B22222', zorder=1.5)
    ax.add_patch(kominek_obudowa)

    kominek_wyciag = patches.Rectangle((-3.5, 0), 3.0, 10.0, color='#B22222', zorder=1.4)
    ax.add_patch(kominek_wyciag)

    # Wzór cegieł na kominku (dolna część)
    for cy in range(-5, 0, 1):
        ax.plot([-4.5, 0.5], [cy, cy], color='#D3D3D3', linewidth=1, zorder=1.6)
        offset = 0.5 if (cy % 2 == 0) else 0.0
        for cx in range(-4, 1, 1):
            ax.plot([cx + offset, cx + offset], [cy, cy - 1], color='#D3D3D3', linewidth=1, zorder=1.6)

    # Wzór cegieł na wyciągu kominowym (górna część)
    for cy in range(0, 11, 1):
        ax.plot([-3.5, -0.5], [cy, cy], color='#D3D3D3', linewidth=1, zorder=1.5)
        offset = 0.5 if (cy % 2 == 0) else 0.0
        for cx in range(-3, 0, 1):
            ax.plot([cx + offset, cx + offset], [cy, cy + 1], color='#D3D3D3', linewidth=1, zorder=1.5)

    # Palenisko
    kominek_palenisko = patches.Rectangle((-3.5, -6), 3.0, 3.0, color='black', zorder=2)
    ax.add_patch(kominek_palenisko)
    # Ogień
    ogien_zew = patches.Polygon([[-2.8, -6.0], [-1.2, -6.0], [-2.0, -4.2]], color='#FF9800', zorder=2.5)
    ogien_wew = patches.Polygon([[-2.5, -6.0], [-1.5, -6.0], [-2.0, -4.7]], color='#FFEB3B', zorder=2.6)
    ax.add_patch(ogien_zew)
    ax.add_patch(ogien_wew)
    drewno = patches.Rectangle([-2.7, -5.8], 1.4, 0.3, color='#5D4037', zorder=2.4)
    ax.add_patch(drewno)
    # Półka kominkowa
    polka = patches.Rectangle((-4.8, -0.5), 5.6, 0.5, color='#3E2723', zorder=2)
    ax.add_patch(polka)

    # 4. Choinka
    pien = patches.Rectangle((-7.5, -6.5), 1.0, 1.5, color='#4E342E', zorder=1.5)
    ax.add_patch(pien)
    choinka_dol = patches.Polygon([[-9.5, -5.0], [-4.5, -5.0], [-7.0, -2.0]], color='#1B5E20', zorder=2)
    choinka_srodek = patches.Polygon([[-9.0, -2.5], [-5.0, -2.5], [-7.0, 0.5]], color='#2E7D32', zorder=2.1)
    choinka_gora = patches.Polygon([[-8.2, 0.0], [-5.8, 0.0], [-7.0, 2.5]], color='#388E3C', zorder=2.2)
    ax.add_patch(choinka_dol)
    ax.add_patch(choinka_srodek)
    ax.add_patch(choinka_gora)

    ax.plot(-7.0, 2.7, '*', color='#FFD700', markersize=18, zorder=3)
    kolory_bombek = ['#FF1744', '#FFEA00', '#2979FF', '#FF9100']
    pozycje_bombek = [ 
        (-7.0, -1.0), (-6.0, -2.0), (-8.0, -2.2), (-7.5, -3.5),
        (-6.5, -3.8), (-8.5, -4.3), (-5.5, -4.5), (-7.0, -4.8)
    ]
    for i, (bx, by) in enumerate(pozycje_bombek):
        bombka = patches.Circle((bx, by), 0.25, color=kolory_bombek[i % len(kolory_bombek)], zorder=3)
        ax.add_patch(bombka)

def rysuj_mikolaja(kolor_tla, liczba_sniegu, kolor_skory, dlugosc_brody, sadza_poziom, kolor_stroju):
    """Tworzy i zwraca obiekt Figure z rysunkiem."""
    fig, ax = plt.subplots(figsize=(8, 8))
    fig.patch.set_facecolor(kolor_tla)

    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    ax.set_aspect('equal')

    # Tło pokoju
    rysuj_pokoj(ax, kolor_tla, liczba_sniegu)

    # Współczynnik przesunięcia Mikołaja w prawo
    dx = 4.5

    # Worek z prezentami za Mikołajem
    worek = patches.Circle((-3.5 + dx, -2.5), 2.2, color='#8B4513', zorder=2)
    ax.add_patch(worek)
    ax.plot([-4.5 + dx, -2.5 + dx], [-0.5, -0.8], color='#FFD700', linewidth=4, zorder=3)

    # Nogi
    nogawka_lewa = patches.Rectangle((-1.5 + dx, -7.0), 0.8, 2.0, color=kolor_stroju, zorder=2)
    nogawka_prawa = patches.Rectangle((0.7 + dx, -7.0), 0.8, 2.0, color=kolor_stroju, zorder=2)
    ax.add_patch(nogawka_lewa)
    ax.add_patch(nogawka_prawa)

    but_lewy = patches.Ellipse((-1.1 + dx, -7.2), 1.2, 0.6, color='black', zorder=3)
    but_prawy = patches.Ellipse((1.1 + dx, -7.2), 1.2, 0.6, color='black', zorder=3)
    ax.add_patch(but_lewy)
    ax.add_patch(but_prawy)

    # Strój Mikołaja (kolor wybrany przez użytkownika)
    brzuch = patches.Ellipse((0 + dx, -3), 6, 5, color=kolor_stroju, zorder=2)
    ax.add_patch(brzuch)

    pas = patches.Rectangle((-2.9 + dx, -3.3), 5.8, 0.6, color='black', zorder=3)
    ax.add_patch(pas)
    klamra = patches.Rectangle((-0.5 + dx, -3.4), 1.0, 0.8, fill=False, edgecolor='#FFD700', linewidth=3, zorder=4)
    ax.add_patch(klamra)

    # Ręce
    reka_lewa = patches.Ellipse((-3.0 + dx, -2.5), 1.8, 0.8, angle=30, color=kolor_stroju, zorder=3)
    rekawiczka_lewa = patches.Circle((-3.8 + dx, -2.1), 0.5, color='white', zorder=4)
    ax.add_patch(reka_lewa)
    ax.add_patch(rekawiczka_lewa)

    reka_prawa = patches.Ellipse((3.0 + dx, -2.0), 1.8, 0.8, angle=-30, color=kolor_stroju, zorder=3)
    rekawiczka_prawa = patches.Circle((3.8 + dx, -1.2), 0.5, color='white', zorder=4)
    ax.add_patch(reka_prawa)
    ax.add_patch(rekawiczka_prawa)

    # Twarz (kolor kontrolowany przez użytkownika)
    twarz = patches.Circle((0 + dx, 1), 1.8, color=kolor_skory, zorder=3)
    ax.add_patch(twarz)

    oko_lewe = patches.Circle((-0.6 + dx, 1.3), 0.15, color='black', zorder=4)
    oko_prawe = patches.Circle((0.6 + dx, 1.3), 0.15, color='black', zorder=4)
    ax.add_patch(oko_lewe)
    ax.add_patch(oko_prawe)

    nos = patches.Circle((0 + dx, 0.9), 0.2, color='#E57373', zorder=5)
    ax.add_patch(nos)

    # Broda (promień kontrolowany suwakiem)
    punkty_brody = [ 
        (0 + dx, -1), (-0.7 + dx, -0.8), (0.7 + dx, -0.8),
        (-1.2 + dx, -0.3), (1.2 + dx, -0.3), (-0.4 + dx, -1.4), (0.4 + dx, -1.4)
    ]
    for px, py in punkty_brody:
        czesc_brody = patches.Circle((px, py), dlugosc_brody, color='white', zorder=4)
        ax.add_patch(czesc_brody)

    # Czapka
    czapka_x = [-1.8 + dx, 1.8 + dx, 0 + dx]
    czapka_y = [2.2, 2.2, 5.5]
    czapka = patches.Polygon(xy=list(zip(czapka_x, czapka_y)), color=kolor_stroju, zorder=4)
    ax.add_patch(czapka)

    futro_czapki = patches.Rectangle((-1.9 + dx, 1.9), 3.8, 0.5, color='white', zorder=5)
    ax.add_patch(futro_czapki)

    pompon = patches.Circle((0 + dx, 5.6), 0.4, color='white', zorder=5)
    ax.add_patch(pompon)

    # Dodawanie sadzy kominkowej na Mikołaja (na ubranie i twarz)
    if sadza_poziom > 0:
        random.seed(42) # Stały seed, aby plamy sadzy nie skakały losowo przy zmianach innych suwaków
        for _ in range(sadza_poziom):
            # Losowanie punktów na obszarze ciała Mikołaja (wokół osi dx)
            szx = random.uniform(-2.5 + dx, 2.5 + dx)
            szy = random.uniform(-6.0, 4.0)
            promien_sadzy = random.uniform(0.1, 0.35)
            sadza = patches.Circle((szx, szy), promien_sadzy, color='#37474F', alpha=random.uniform(0.4, 0.85), zorder=6)
            ax.add_patch(sadza)

    plt.axis('off')
    return fig

# Streamlit App UI
lens = st.set_page_config(page_title="Świąteczna Kartka", layout="centered")
st.title("🎄 Generator Świątecznych Kartek")

# Sidebar panel z kontrolkami
st.sidebar.header("Ustawienia Kartki")
imię = st.sidebar.text_input("Wpisz swoje imię:", "Marek")
liczba_sniegu = st.sidebar.slider("Liczba płatków śniegu za oknem:", min_value=0, max_value=50, value=15)

# KONTROLKI KOLORÓW I WYGLĄDU MIKOŁAJA:
kolor_skory = st.sidebar.color_picker("Kolor skóry Mikołaja:", "#FFD1A9")
kolor_stroju = st.sidebar.color_picker("Kolor stroju Mikołaja:", "#D32F2F")
dlugosc_brody = st.sidebar.slider("Długość (bujność) brody:", min_value=0.5, max_value=1.5, value=0.9, step=0.1)
sadza_poziom = st.sidebar.slider("Ilość sadzy z kominka na Mikołaju:", min_value=0, max_value=80, value=0, step=5)

# Słownik z ładnymi kolorami tła do wyboru
opcje_kolorow = {
    "Jasno kremowy": "#FFFDD0",
    "Tradycyjny zielony": "#D0F0C0",
    "Jasny błękit": "#E0F7FA",
    "Subtelny szary": "#F5F5F5"
}
wybrany_opis = st.sidebar.selectbox("Wybierz kolor ścian pokoju:", list(opcje_kolorow.keys()))
kolor_tla = opcje_kolorow[wybrany_opis]

# Wyświetlanie spersonalizowanych życzeń
st.subheader(f"❄️ Wesołych Świąt, {imię}! ❄️")
st.write("Oto Twój spersonalizowany, przytulny pokój z kominkiem i Świętym Mikołajem.")

# Renderowanie rysunku z nowymi parametrami
fig = rysuj_mikolaja(kolor_tla, liczba_sniegu, kolor_skory, dlugosc_brody, sadza_poziom, kolor_stroju)
st.pyplot(fig)
