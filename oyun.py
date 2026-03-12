import flet as ft
import random
import os

# --- GELİŞMİŞ DOSYA TABANLI CEVAP MOTORU ---
class UltraCevapMotoru:
    def __init__(self, kategoriler):
        self.kategoriler = kategoriler
        self.cevaplar = {kat: [] for kat in kategoriler}
        self.dosyalari_hazirla()

    def dosyalari_hazirla(self):
        for kat in self.kategoriler:
            dosya_adi = f"{kat}.txt"
            if not os.path.exists(dosya_adi):
                with open(dosya_adi, "w", encoding="utf-8") as f:
                    f.write(f"Lan bu {kat} hakkında sorma dedik ya! (İçeriği doldurmayı unutma)\n")
            
            with open(dosya_adi, "r", encoding="utf-8") as f:
                satirlar = [s.strip() for s in f.readlines() if s.strip()]
                random.shuffle(satirlar) 
                self.cevaplar[kat] = satirlar

    def cevap_ver(self, kategori):
        if not self.cevaplar[kategori]:
            self.dosyalari_hazirla()
        return self.cevaplar[kategori].pop(0)

# --- GÜNCELLENMİŞ KATEGORİ LİSTESİ ---
KATEGORI_LISTESI = [
    "basri", "bugra", "sinan", "cevahir", "alperen", "umut", 
    "gizem", "melike", "izel", "seher",
    "para", "ask", "saglik", "kariyer", "evlilik", 
    "hava_durumu", "seyehat", "olum", "genel"
]
motor = UltraCevapMotoru(KATEGORI_LISTESI)

def main(page: ft.Page):
    page.title = "Kuledeki Atarlı Falcı v3.5 - Arkadaş İnfaz Modu"
    page.vertical_alignment = "center"
    page.horizontal_alignment = "center"
    page.bgcolor = "#1a1a1a" 
    page.padding = 0

    resim_yolu = os.path.join(os.path.dirname(__file__), "arkaplan_9_16.png")

    def trolle(e):
        soru = soru_alani.value.lower()
        if not soru:
            sonuc_yazisi.value = "Lan bir şey yazsana! Boş havaya mı bakıyoruz?"
            page.update()
            return

        # --- GELİŞMİŞ KATEGORİ SEÇİCİ (YENİ EKİP DAHİL) ---
        
        # Önce Arkadaş İsimleri (Öncelikli)
        if "basri" in soru: kat = "basri"
        elif "buğra" in soru or "bugra" in soru: kat = "bugra"
        elif "sinan" in soru: kat = "sinan"
        elif "cevahir" in soru: kat = "cevahir"
        elif "alperen" in soru: kat = "alperen"
        elif "umut" in soru: kat = "umut"
        elif "gizem" in soru: kat = "gizem"
        elif "melike" in soru: kat = "melike"
        elif "izel" in soru or "emine" in soru: kat = "izel"
        elif "seher" in soru: kat = "seher"
        
        # Sonra Genel Kategoriler
        elif any(k in soru for k in ["para", "zengin", "maaş", "borç", "altın", "dolar"]): kat = "para"
        elif any(k in soru for k in ["aşk", "sev", "manita", "flört", "sevgili", "ayrıl"]): kat = "ask"
        elif any(k in soru for k in ["sağlık", "hasta", "doktor", "tip", "vücut", "ameliyat"]): kat = "saglik"
        elif any(k in soru for k in ["iş", "kariyer", "patron", "terfi", "kovul", "mülakat"]): kat = "kariyer"
        elif any(k in soru for k in ["evlen", "düğün", "koca", "karı", "nikah", "nişan"]): kat = "evlilik"
        elif any(k in soru for k in ["hava", "yağmur", "kar", "güneş", "fırtına"]): kat = "hava_durumu"
        elif any(k in soru for k in ["git", "gezi", "tatil", "uçak", "yolculuk", "bilet"]): kat = "seyehat"
        elif any(k in soru for k in ["ölüm", "mezat", "geber", "vasiyet", "öl", "tabut"]): kat = "olum"
        else: kat = "genel"

        sonuc_yazisi.value = motor.cevap_ver(kat)
        page.update()

    # --- UI BİLEŞENLERİ (DEĞİŞMEDİ) ---
    arka_plan = ft.Image(src=resim_yolu, width=420, height=800, fit="cover")

    soru_alani = ft.TextField(
        label="Sor ve ikile...", border_color="amber", width=300, 
        bgcolor="#55000000", color="white", text_align="center"
    )

    buton = ft.ElevatedButton(
        content=ft.Text("KADERİNE TÜKÜR", weight="bold"),
        bgcolor="amber", color="black", width=280, height=50, on_click=trolle
    )

    sonuc_yazisi = ft.Text(value="", size=18, color="amber", weight="bold", text_align="center")

    icerik = ft.Column(
        controls=[
            ft.Container(height=480), 
            ft.Row([soru_alani], alignment="center"),
            ft.Container(height=10),
            ft.Row([buton], alignment="center"),
            ft.Container(height=20),
            ft.Row([
                ft.Container(
                    content=sonuc_yazisi, padding=15, bgcolor="#AA000000", 
                    border_radius=10, width=320
                )
            ], alignment="center")
        ],
        alignment="start"
    )

    ana_tasarim = ft.Container(
        content=ft.Stack([arka_plan, icerik]),
        width=420, height=800, clip_behavior="antiAlias", border_radius=15
    )

    page.add(ft.Row([ana_tasarim], alignment="center"))

if __name__ == "__main__":
    ft.app(target=main)