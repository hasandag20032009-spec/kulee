import streamlit as st
import random
import os

# Sayfa ayarları (Tarayıcı sekmesinde görünecek kısım)
st.set_page_config(page_title="Büyücü Kulesi", page_icon="🔮")

# Arka plan ve yazı tipi için basit bir stil
st.markdown("""
    <style>
    .main {
        background-color: #1a1a1a;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background-color: #6a0dad;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# Dosyadan rastgele satır seçen fonksiyon
def dosya_oku(dosya_adi):
    if os.path.exists(dosya_adi):
        try:
            with open(dosya_adi, "r", encoding="utf-8") as f:
                satirlar = [line.strip() for line in f.readlines() if line.strip()]
                if satirlar:
                    return random.choice(satirlar)
                return "Bu dosyanın içi boş!"
        except:
            return "Dosya okunurken bir büyü bozuldu!"
    return f"{dosya_adi} kulede bulunamadı!"

# Rehber (Senin dosyalarınla birebir aynı olmalı)
rehber = {
    "bugra": "bugra.txt", "sinan": "sinan.txt", "umut": "umut.txt",
    "izel": "izel.txt", "emine": "izel.txt", "melike": "melike.txt",
    "seher": "seher.txt", "gizem": "gizem.txt", "cevahir": "cevahir.txt",
    "aşk": "ask.txt", "para": "para.txt", "ölüm": "olum.txt", "evlilik": "evlilik.txt"
}

# Web Arayüzü
st.title("🔮 Büyücü Kulesi v1.0")
st.write("Hasan Hüseyin Dağ gururla sunar...")

girdi = st.text_input("Kurbanın adını veya bir konu yaz (Örn: Sinan, Aşk):")

if st.button("Kehaneti Göster"):
    if girdi:
        girdi_temiz = girdi.lower().strip()
        bulundu = False
        
        for anahtar, dosya in rehber.items():
            if anahtar in girdi_temiz:
                cevap = dosya_oku(dosya)
                st.success(f"💀 {cevap}")
                bulundu = True
                break
        
        if not bulundu:
            genel_cevap = dosya_oku("genel.txt")
            st.info(f"🔮 {genel_cevap}")
    else:

        st.error("Büyücü boşluğa bakmaz, bir şey yaz!")
