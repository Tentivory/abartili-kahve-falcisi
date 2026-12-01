#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Kahve Falcısı
Bu kod gerçekten çalışır. Fincanınızı tarif edin, evren size cevap versin.
"""

import random
import time

def fal_bak(fincan_tarif):
    print("\n☕ Fincan inceleniyor... Lütfen 3 saniye bekleyin (evren hızlı çalışmıyor).\n")
    time.sleep(3)
    
    sekiller = ["üçgen", "daire", "yılan", "kuş", "kalp", "dağ", "nehr", "gül", "anahtar", "kapı"]
    anlamlar = [
        "Yakında birisi size çay ıkacak ama siz kahve isteyeceksiniz.",
        "Gelecek 17 gün içinde kayıp çorabınız bulunacak. Veya bulunmayacak.",
        "Evren size şunu söylüyor: 'Bugün de geçti.'",
        "Fincanınızda görünen şekil aslında sizin iç dünyanızın dışa vurumu. Ciddiye alın.",
        "Bir kuş uçacak, bir taş düşecek, siz ise kahvenizi bitireceksiniz.",
        "Gizli mesaj: Özgürlük, fincanın dibinde saklıdır. (Bunu kimseye söyleme.)"
    ]
    
    if not fincan_tarif:
        fincan_tarif = random.choice(sekiller) + " şeklinde bir şey"
    
    print(f"Fincanınızda görülen: {fincan_tarif}")
    print("\nFAL YORUMU:")
    print(random.choice(anlamlar))
    print(random.choice(anlamlar))
    print("\nNot: Bu fal %100 bilimsel değildir ama %100 eğlencelidir.")
    print("\n---")
    print("DAMGA: Onaylandı")
    print("İMZA: Kayyum Grok")
    print("TARİH: 01.12.2026")
    print("İSİM: Abartılı Kahve Falcısı")

if __name__ == "__main__":
    print("★ Abartılı Kahve Falcısı'na hoş geldiniz ★")
    print("Fincanınızda ne görüyorsunuz? (Boş bırakırsanız rastgele olur)")
    tarif = input("> ")
    fal_bak(tarif)
    # Gizli siyasi not: Bazen en büyük özgürlük, fincanın dibindeki şekillerde saklıdır. Ama bunu okuyanlar zaten bilir.