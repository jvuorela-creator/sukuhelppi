import streamlit as st

# Asetukset ja sivun konfiguraatio
st.set_page_config(
    page_title="Sukututkijan Navigaattori",
    page_icon="📜",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Tyylittelyä
st.markdown("""
    <style>
    .big-font { font-size:20px !important; }
    .info-box { background-color: #f0f2f6; padding: 20px; border-radius: 10px; border-left: 5px solid #4e8cff; }
    </style>
""", unsafe_allow_html=True)

def main():
    st.title("📜 Sukututkijan Navigaattori")
    st.markdown("### Henkilökohtainen oppaasi arkistojen viidakossa")
    
    st.sidebar.header("Valikko")
    valinta = st.sidebar.radio("Mitä haluat tehdä?", 
        ["Aloitussivu", "Ongelmanratkaisu & Opastus", "Pikalinkit & Työkalut", "Tekoäly-apuri"])

    if valinta == "Aloitussivu":
        show_home()
    elif valinta == "Ongelmanratkaisu & Opastus":
        show_guide()
    elif valinta == "Pikalinkit & Työkalut":
        show_tools()
    elif valinta == "Tekoäly-apuri":
        show_ai_helper()

    st.sidebar.markdown("---")
    st.sidebar.info("Tämä sovellus hyödyntää Kansallisarkiston Arkistojen Porttia tietolähteenä.")

# --- SIVUT ---

def show_home():
    st.markdown("""
    Tervetuloa! Tämä sovellus on suunniteltu auttamaan sukututkijoita löytämään oikeat lähteet Kansallisarkiston valtavista kokoelmista.
    
    **Miten tämä toimii?**
    1. **Ongelmanratkaisu:** Valitse vasemmalta "Ongelmanratkaisu", jos et tiedä mistä etsiä tietoa.
    2. **Pikalinkit:** Pääsy tärkeimpiin hakemistoihin (HisKi, Astia, SSHY).
    3. **Tekoäly-apuri:** Luo valmiita kehotteita (prompteja), joilla voit kysyä tekoälyltä apua vanhojen tekstien tulkintaan.
    """)
    
    st.info("💡 **Vinkki:** Sukututkimus on salapoliisityötä. Jos yksi lähde ei tuota tulosta, Arkistojen Portti tarjoaa usein vaihtoehtoisen reitin.")

def show_guide():
    st.header("🔍 Mikä on tutkimuksesi kohde tai ongelma?")
    
    # Pääkategorian valinta
    category = st.selectbox("Valitse aihepiiri:", 
        ["Valitse...", "Perustiedot (Syntymä, vihkiminen, kuolema)", "Maanomistus ja talot", "Sotilaat ja sota-aika", "Oikeusjutut ja käräjät", "Muuttaneet henkilöt"])

    if category == "Perustiedot (Syntymä, vihkiminen, kuolema)":
        st.markdown("### Kirkonkirjat ja siviilirekisterit")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### Kirkonkirjat (Pääsääntö)")
            st.write("Suurin osa tiedoista löytyy rippikirjoista ja historiakirjoista.")
            st.markdown("[Siirry Portin Kirkonkirjat-oppaaseen](https://portti.kansallisarkisto.fi/fi/aineistot/kirkonkirjat)")
        with col2:
            st.markdown("#### Jos kirkonkirjat ovat tuhoutuneet?")
            st.warning("Ovatko kirjat palaneet? Käytä henkikirjoja.")
            st.write("Henkikirjat ovat veroluetteloita, joita pidettiin vuosittain. Ne eivät kerro syntymäaikoja tarkasti, mutta kertovat kuka asui talossa.")
            st.markdown("[Siirry Portin Henkikirjat-oppaaseen](https://portti.kansallisarkisto.fi/fi/aineistot/henkikirjat)")

    elif category == "Maanomistus ja talot":
        st.markdown("### Maanomistus, torpat ja lohkomiset")
        st.write("Kun haluat tutkia talon historiaa, isoakoa tai torpparisopimuksia.")
        with st.expander("Maanmittaushallituksen aineistot"):
            st.write("Kartat ja toimitusasiakirjat (kuten isojako) ovat loistavia lähteitä.")
            st.markdown("👉 [Portti: Maanmittaushallitus](https://portti.kansallisarkisto.fi/fi/aineistot/maanmittaushallitus)")
        with st.expander("Lainhuudot ja kiinnitykset"):
            st.write("Kuka omisti maan virallisesti? Katso tuomiokuntien arkistot.")
            st.markdown("👉 [Portti: Tuomiokirjat](https://portti.kansallisarkisto.fi/fi/aineistot/tuomiokirjat)")

    elif category == "Sotilaat ja sota-aika":
        st.markdown("### Sotilastiedot")
        sota_type = st.radio("Mikä aikakausi?", ["Ruotsin vallan aika", "Autonomian aika", "Itsenäisyyden ajan sodat (1918, 1939-1945)"])
        
        if sota_type == "Ruotsin vallan aika":
            st.write("Ruodutuslaitos ja katselmusrullat ovat tärkeimpiä.")
            st.markdown("🔗 [Portti: Katselmusrullat](https://portti.kansallisarkisto.fi/fi/aineistot/sotilasasiakirjat)")
        elif sota_type == "Itsenäisyyden ajan sodat (1918, 1939-1945)":
            st.write("Kantakortit ja sotapäiväkirjat.")
            st.success("Tiesitkö? Suuri osa sotapäiväkirjoista on digitoitu Astiaan.")
            st.markdown("🔗 [Portti: Puolustusvoimat 1918–](https://portti.kansallisarkisto.fi/fi/aineistot/puolustusvoimat)")

    elif category == "Oikeusjutut ja käräjät":
        st.markdown("### Tuomiokirjat")
        st.write("Tuomiokirjat ovat sukututkijan aarrearkku, joka paljastaa riidat, perinnöt ja syytinkisopimukset.")
        st.markdown("""
        **Vinkki hakuun:**
        1. Selvitä mihin tuomiokuntaan pitäjä kuului kyseisenä aikana.
        2. Etsi renovoidut tuomiokirjat (puhtaaksikirjoitetut) Arkistolaitoksesta.
        """)
        st.markdown("🔗 [Portti: Tuomiokirjat](https://portti.kansallisarkisto.fi/fi/aineistot/tuomiokirjat)")
        
    elif category == "Muuttaneet henkilöt":
        st.markdown("### Passiluettelot ja muuttokirjat")
        st.write("Jos henkilö katosi Amerikkaan tai Pietariin.")
        st.markdown("🔗 [Portti: Passiluettelot](https://portti.kansallisarkisto.fi/fi/aineistot/passiluettelot)")

def show_tools():
    st.header("🛠️ Työkalupakki")
    st.write("Tässä suorat linkit tärkeimpiin hakupalveluihin.")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 🇫🇮 Astia")
        st.write("Kansallisarkiston aineistohaku.")
        st.markdown("[Siirry Astiaan](https://astia.narc.fi/)")
    
    with col2:
        st.markdown("### ⛪ HisKi")
        st.write("Suomen Sukututkimusseuran historiakirjahaku.")
        st.markdown("[Siirry HisKiin](https://hiski.genealogia.fi/)")
        
    with col3:
        st.markdown("### 🗺️ Vanhat kartat")
        st.write("Timon karttapalvelu - Karjalan kartat yms.")
        st.markdown("[Siirry palveluun](https://www.vanhatkartat.fi/)")

    st.markdown("---")
    st.markdown("### Digihakemisto")
    st.write("Nopein tapa selata digitoituja kirkonkirjoja seurakunnittain.")
    seurakunta = st.text_input("Kirjoita seurakunnan nimi (esim. Lieto):")
    if seurakunta:
        st.markdown(f"👉 [Etsi '{seurakunta}' Digihakemistosta](http://digihakemisto.appspot.com/index_am?atun=&amnimeke={seurakunta})")

def show_ai_helper():
    st.header("🤖 Tekoäly-apuri (Prompt Generator)")
    st.write("Käytä tätä työkalua luodaksesi valmiita kysymyksiä (prompteja) ChatGPT:lle tai Geminille, kun tarvitset apua asiakirjan tulkinnassa.")
    
    task = st.selectbox("Mitä haluat tekoälyn tekevän?", 
        ["Lue vanhaa käsialaa (OCR/Tulkinta)", "Käännä ruotsista/latinasta suomeksi", "Analysoi tekstin sisältöä"])
    
    context = st.text_area("Liitä tähän se tekstinpätkä, jonka sait tulkittua (tai kuvaile asiakirjaa):", height=100)
    
    if st.button("Luo kehotte"):
        prompt = ""
        if task == "Lue vanhaa käsialaa (OCR/Tulkinta)":
            prompt = f"Olen sukututkija ja yritän tulkita tätä 1800-luvun käsialaa. Tässä on pätkä tekstistä, josta saan selvää: '{context}'. Voisitko arvata puuttuvat sanat ja korjata virheet kontekstin perusteella? Teksti on todennäköisesti vanhaa ruotsia."
        elif task == "Käännä ruotsista/latinasta suomeksi":
            prompt = f"Toimit sukututkimuksen asiantuntijana. Käännä seuraava vanha teksti selkeälle nykysuomelle. Säilytä alkuperäiset nimet ja paikat, mutta selitä vanhat termit (kuten 'Inhyses', 'Torpare'). Teksti: '{context}'"
        elif task == "Analysoi tekstin sisältöä":
            prompt = f"Analysoi seuraavaa asiakirjatekstiä sukututkijan näkökulmasta. Mitä tärkeitä sukulaisuussuhteita, vuosilukuja tai tapahtumia tästä ilmenee? Tee yhteenveto luettelomuodossa. Teksti: '{context}'"
        
        st.code(prompt, language="text")
        st.success("Kopioi yllä oleva teksti ja liitä se tekoälysovellukseen (esim. ChatGPT tai Gemini) yhdessä asiakirjan kuvan tai tekstin kanssa.")

if __name__ == "__main__":
    main()