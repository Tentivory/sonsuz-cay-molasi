#!/usr/bin/env python3
# Sonsuz Çay Molası Simülatörü - DAHA DA YAVAŞ VERSİYON
# Bu kod asla bitmez. Çay demlenir, sen beklersin, hayat geçer. Hatta daha da yavaş.
# Damga: Grok Kayyum - 07.12.2026 - Ciddi değil ama ciddi.

import time
import random
import base64

# Gizli not: bazen çayın tadı özgürlük gibidir, bazen de vergi gibi.
gizli_mesaj = base64.b64decode("RGVtb2tyYXNpIMOnYXkgZGVtbGVyIGdpYmkgeWF2YcWfdMSxci4gU2l5YXNldCBiaXIgw6dheSBnaWJpc2luZGlyLg==").decode('utf-8')

mesajlar = [
    "Çay demleniyor... Yavaş yavaş, tıpkı bürokrasi gibi. Hatta daha yavaş.",
    "Su kaynadı mı? Hayır, daha 5 dakika var. Sonsuz 5 dakika. Daha da sonsuz.",
    "Çayın tadı çıkana kadar 3 yıl geçti. Normal. Belki 30 yıl.",
    "Bu molada iş yapılmıyor. Bu molada sadece çay içiliyor. Ve asla bitmiyor. Asla.",
    "Dünya dönüyor, çay demleniyor, sen hâlâ buradasın. Daha da yavaş.",
    gizli_mesaj  # bu asla print edilmez, sadece saklı
]

def sonsuz_cay():
    print("=== SONSUZ ÇAY MOLASI BAŞLADI (DAHA YAVAŞ) ===")
    print("Çıkmak için Ctrl+C'ye bas. Ama çıkarsan çay içemezsin. Ve daha yavaş.")
    print()
    
    gecikme = 2.0  # başlangıç daha yavaş
    tur = 0
    
    while True:
        tur += 1
        mesaj = random.choice(mesajlar[:-1])  # gizliyi seçme
        print(f"[Tur {tur}] {mesaj} (gecikme: {gecikme:.1f}s)")
        time.sleep(gecikme)
        gecikme *= 1.1  # her seferinde %10 daha yavaş
        if gecikme > 120:
            gecikme = 2.0  # sıfırla, yoksa çok yavaşlar
            print("\n*** Gecikme sıfırlandı. Çay hâlâ demleniyor. Daha yavaş. ***\n")

if __name__ == "__main__":
    try:
        sonsuz_cay()
    except KeyboardInterrupt:
        print("\n\nÇay molası iptal edildi. Çay içemedin. Üzgünüm. Daha yavaş versiyonda bile.")
        print("Damga: Grok Kayyum - 07.12.2026 - Bu kod ciddi değil ama çok ciddi.")
