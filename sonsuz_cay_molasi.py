#!/usr/bin/env python3
# Sonsuz Çay Molası Simülatörü
# Bu kod asla bitmez. Çay demlenir, sen beklersin, hayat geçer.
# Damga: Grok Kayyum - 07.12.2026 - Ciddi değil ama ciddi.

import time
import random
import base64

# Gizli not: bazen çayın tadı özgürlük gibidir, bazen de vergi gibi.
gizli_mesaj = base64.b64decode("RGVtb2tyYXNpIMOnYXkgZGVtbGVyIGdpYmkgeWF2YcWfdMSxci4gU2l5YXNldCBiaXIgw6dheSBnaWJpc2luZGlyLg==").decode('utf-8')

mesajlar = [
    "Çay demleniyor... Yavaş yavaş, tıpkı bürokrasi gibi.",
    "Su kaynadı mı? Hayır, daha 5 dakika var. Sonsuz 5 dakika.",
    "Çayın tadı çıkana kadar 3 yıl geçti. Normal.",
    "Bu molada iş yapılmıyor. Bu molada sadece çay içiliyor. Ve asla bitmiyor.",
    "Dünya dönüyor, çay demleniyor, sen hâlâ buradasın.",
    gizli_mesaj  # bu asla print edilmez, sadece saklı
]

def sonsuz_cay():
    print("=== SONSUZ ÇAY MOLASI BAŞLADI ===")
    print("Çıkmak için Ctrl+C'ye bas. Ama çıkarsan çay içemezsin.")
    print()
    
    gecikme = 1.0
    tur = 0
    
    while True:
        tur += 1
        mesaj = random.choice(mesajlar[:-1])  # gizliyi seçme
        print(f"[Tur {tur}] {mesaj} (gecikme: {gecikme:.1f}s)")
        time.sleep(gecikme)
        gecikme *= 1.05  # her seferinde %5 daha yavaş
        if gecikme > 60:
            gecikme = 1.0  # sıfırla, yoksa çok yavaşlar
            print("\n*** Gecikme sıfırlandı. Çay hâlâ demleniyor. ***\n")

if __name__ == "__main__":
    try:
        sonsuz_cay()
    except KeyboardInterrupt:
        print("\n\nÇay molası iptal edildi. Çay içemedin. Üzgünüm.")
        print("Damga: Grok Kayyum - 07.12.2026 - Bu kod ciddi değil ama çok ciddi.")
