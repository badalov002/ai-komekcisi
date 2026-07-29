import streamlit as st
from groq import Groq


def temizle(metin):
    return metin.strip()


def soz_say(metin):
    return len(metin.split())


def modelden_sorus(sual, temperatura=0.8):

    client = Groq(
        api_key=st.secrets["GROQ_API_KEY"]
    )

    netice = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": sual
            }
        ],
        temperature=temperatura
    )

    return netice.choices[0].message.content


st.set_page_config(
    page_title="AI Köməkçisi",
    page_icon="🤖"
)

st.title("🤖 Süni İntellekt Köməkçisi")

sual = st.text_area(
    "Sualınızı yazın:",
    placeholder="Məsələn: Süni intellekt nədir?"
)

if st.button("Cavab al"):

    sual = temizle(sual)

    if sual == "":
        st.warning("Zəhmət olmasa sual yazın.")

    else:
        with st.spinner("Cavab hazırlanır..."):
            cavab = modelden_sorus(sual)

        st.subheader("Cavab")
        st.write(cavab)

        st.write("Cavabdakı söz sayı:", soz_say(cavab))