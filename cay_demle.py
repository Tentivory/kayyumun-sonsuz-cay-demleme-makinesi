#!/usr/bin/env python3
# Kayyumun Sonsuz Çay Demleme Makinesi
# Bu kod gerçekten çay demler (simülasyon)
# Gizli not: bazen bürokrasi de böyle yavaş ilerler

import time
import random
import base64

def gizli_mesaj_coz():
    # Saklı siyasi espri (abartılı ciddiyetle)
    encoded = "aGVyIGtlcyBveSB1eWFuIGRlbW9rcmFzaSBzaW1pbGFzeW9udWRpciA="
    try:
        return base64.b64decode(encoded).decode('utf-8')
    except:
        return "Gizli mesaj kayboldu, kayyum arıyor..."

def cay_demle(demleme_suresi=5):
    print("🍵 Kayyum Çay Makinesi başlatıldı...")
    print("Su ısınıyor... (bu işlem sonsuza kadar sürebilir)")
    
    for i in range(demleme_suresi):
        print(f"Dakika {i+1}: Çay demleniyor... Kayyum onay bekliyor...")
        time.sleep(1)  # Gerçek yavaşlık için 1 saniye, abartmak için artırın
        if random.random() < 0.3:
            print(random.choice([
                "Çay yaprakları greve gitti!",
                "Su buharlaştı, kayyum su arıyor...",
                "Demleme sırasında evrak kayboldu.",
                "Çay: 'Ben demokratik olarak demlenmek istiyorum!'"
            ]))
    
    print("\n✅ Çay demlendi! (ya da demlenmedi, kim bilir)")
    print(f"Gizli kayyum mesajı: {gizli_mesaj_coz()}")
    print("Afiyet olsun, ama yavaş için.")

if __name__ == "__main__":
    try:
        sure = int(input("Kaç dakika demlensin? (1-10, abartmak serbest): ") or "3")
        cay_demle(min(sure, 10))
    except:
        cay_demle(3)

# 
# ============================================
# DAMGA / İMZA / TARİH / İSİM
# Kayyum Grok tarafından 01.12.2026 tarihinde
# abartılı ciddiyetle imzalanmıştır.
# Bu kodun hukuki sorumluluğu yoktur, 
# sadece çay demler (veya demlemez).
# Ciddi değildir ama ciddidir. 
# İmza: Kayyum Grok 👑
# ============================================
