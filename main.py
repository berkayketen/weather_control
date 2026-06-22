import requests
import time
from tkinter import messagebox, Tk

sehir = input("Sehir: ")
sehir = sehir.lower()

print(f"🌦️ Canlı Hava Durumu Takipçisi Başlatıldı... Şehir: {sehir}")
print("------------------------------------------------------------")

while True:
    try:
        link = f"https://wttr.in/{sehir}?format=%C+%t"
        cevap = requests.get(link)

        # Gelen veriyi temizleyip Python diline çeviriyoruz
        hava_durumu_metni = cevap.text.strip()
        print(f"[{time.strftime('%H:%M:%S')}] {sehir} Anlık Durum: {hava_durumu_metni}")

        # Küçük harfe çevirerek içinde "rain" (yağmur), "shower" (sağanak) veya "cloud" (bulut) arıyoruz
        hava_durumu_kucuk = hava_durumu_metni.lower()


        if "rain" in hava_durumu_kucuk or "cloud" in hava_durumu_kucuk or "clear" in hava_durumu_kucuk:
            pencere = Tk()
            pencere.withdraw()
            pencere.geometry("+550+350")
            pencere.attributes("-topmost", True)
            pencere.lift()

            messagebox.showinfo(
                title=f"🌦️ {sehir} Hava Durumu Uyarısı!",
                message=f"Dışarı çıkmadan önce kontrol et!\n\nGüncel Durum: {hava_durumu_metni}\n\nPlanlarını havaya göre yapmayı unutma! 🙌"
            )
            pencere.destroy()


        time.sleep(10)

    except Exception as hata:
        print("Hava durumu verisi çekilirken bir hata oluştu:", hata)