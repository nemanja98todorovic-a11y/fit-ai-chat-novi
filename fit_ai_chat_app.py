
import streamlit as st
from ai_chat import get_ai_response

st.set_page_config(page_title="Fit AI Chat", layout="centered")

st.title("🏋️‍♂️ Fit AI Chat – Tvoj lični AI trener")
st.markdown("Unesi svoje ciljeve i razgovaraj sa AI trenerom koji će ti napraviti personalizovani plan ishrane i treninga.")

# Unos korisničkih podataka
with st.form("user_form"):
    pol = st.selectbox("Pol", ["Muško", "Žensko"])
    godine = st.number_input("Godine", 15, 80, 25)
    visina = st.number_input("Visina (cm)", 140, 220, 175)
    tezina = st.number_input("Težina (kg)", 40, 200, 80)
    cilj = st.selectbox("Cilj", ["Mršavljenje", "Dobijanje mišićne mase", "Definicija"])
    submit = st.form_submit_button("Generiši moj plan")

if submit:
    prompt = f"Korisnik ima {godine} godina, {tezina}kg, {visina}cm, pol: {pol}, cilj: {cilj}. Napravi mu plan ishrane i treninga za 7 dana sa 5 obroka dnevno i više opcija po obroku."
    with st.spinner("Generišem tvoj personalizovani plan..."):
        odgovor = get_ai_response(prompt)
    st.success("Tvoj AI plan je spreman:")
    st.markdown(odgovor)

# Chat deo
st.header("💬 Postavi pitanje AI treneru")
user_question = st.text_input("Unesi pitanje:")
if user_question:
    response = get_ai_response(user_question)
    st.markdown(f"**AI trener:** {response}")
