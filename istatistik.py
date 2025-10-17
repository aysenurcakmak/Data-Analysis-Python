import pandas as pd
import matplotlib.pyplot as plt

def elemanSayisi(veri):
    sayac = 0
    for _ in veri:
        sayac += 1
    return sayac

def elemanEkle(liste, eleman):
    uzunluk = elemanSayisi(liste)
    yeniListe = [0] * (uzunluk + 1)
    indeks = 0
    for elemanMevcut in liste:
        yeniListe[indeks] = elemanMevcut
        indeks += 1
    yeniListe[uzunluk] = eleman
    return yeniListe

def sirala(veri):
    veri = veri[:]
    n = elemanSayisi(veri)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - i - 1:
            if veri[j] > veri[j + 1]:
                temp = veri[j]
                veri[j] = veri[j + 1]
                veri[j + 1] = temp
            j += 1
        i += 1
    return veri

def medyanHesapla(veri):
    siralanmisVeri = sirala(veri)
    uzunluk = elemanSayisi(siralanmisVeri)
    if uzunluk % 2 == 1:
        return siralanmisVeri[uzunluk // 2]
    else:
        return (siralanmisVeri[(uzunluk // 2) - 1] + siralanmisVeri[uzunluk // 2]) / 2

def modHesapla(veri):
    frekans = {}
    for deger in veri:
        if deger in frekans:
            frekans[deger] += 1
        else:
            frekans[deger] = 1
    maxF = 0
    for a in frekans:
        if frekans[a] > maxF:
            maxF = frekans[a]
    modlar = []
    for a in frekans:
        if frekans[a] == maxF:
            modlar = elemanEkle(modlar, a)
    return modlar

def yuzdelikHesapla(veri, yuzde):
    siraliVeri = sirala(veri)
    index = (elemanSayisi(siraliVeri) * yuzde) // 100
    return siraliVeri[index]

def aykiriDegerleriBul(veri):
    Q1 = yuzdelikHesapla(veri, 25)
    Q3 = yuzdelikHesapla(veri, 75)
    IQR = Q3 - Q1
    altSinir = Q1 - 1.5 * IQR
    ustSinir = Q3 + 1.5 * IQR
    aykirilar = []
    for x in veri:
        if x < altSinir or x > ustSinir:
            aykirilar = elemanEkle(aykirilar, x)
    return aykirilar

def maksimumBul(veri):
    enBuyuk = veri[0]
    for deger in veri:
        if deger > enBuyuk:
            enBuyuk = deger
    return enBuyuk

def minimumBul(veri):
    enKucuk = veri[0]
    for deger in veri:
        if deger < enKucuk:
            enKucuk = deger
    return enKucuk

def toplamBul(veri):
    toplam = 0
    for deger in veri:
        toplam += deger
    return toplam

dosyaAdi = "C:/Users/nurha/OneDrive/Masaüstü/istatistikOdev1/kiyafet_veri.csv"
df = pd.read_csv(dosyaAdi)
df = df.select_dtypes(include=['number'])

aykiriDegerler = {}
i = 0
sutunSayisi = elemanSayisi(df.columns)
plt.figure(figsize=(10, 5))
for sutun in df.columns:
    i += 1
    plt.subplot(1, sutunSayisi, i)
    plt.boxplot(df[sutun])
    plt.title(sutun)
    aykiriDegerler[sutun] = aykiriDegerleriBul(list(df[sutun]))
plt.show()

sonuclar = {}
for sutun in df.columns:
    filtrelenmisVeri = []
    for x in df[sutun]:
        if x not in aykiriDegerler[sutun]:
            filtrelenmisVeri= elemanEkle(filtrelenmisVeri, x)
    
    ortalama = toplamBul(filtrelenmisVeri) / elemanSayisi(filtrelenmisVeri)
    medyan = medyanHesapla(filtrelenmisVeri)
    mod = modHesapla(filtrelenmisVeri)
    degisimAraligi = maksimumBul(filtrelenmisVeri) - minimumBul(filtrelenmisVeri)
    ortMutSapma = toplamBul([abs(x - ortalama) for x in filtrelenmisVeri]) / elemanSayisi(filtrelenmisVeri)
    varyans = toplamBul([(x - ortalama) ** 2 for x in filtrelenmisVeri]) / (elemanSayisi(filtrelenmisVeri) - 1)
    standartSapma = varyans ** 0.5
    degisimKatsayisi = (standartSapma / ortalama) * 100
    q1 = yuzdelikHesapla(filtrelenmisVeri, 25)
    q3 = yuzdelikHesapla(filtrelenmisVeri, 75)
    ceyreklerAcikligi = q3 - q1
    
    sonuclar[sutun] = {
        "Ortalama": ortalama,
        "Medyan": medyan,
        "Mod": mod,
        "Degisim Araligi": degisimAraligi,
        "Ortalama Mutlak Sapma": ortMutSapma,
        "Varyans": varyans,
        "Standart Sapma": standartSapma,
        "Degisim Katsayisi": degisimKatsayisi,
        "Ceyrekler Acikligi": ceyreklerAcikligi
    }

with open("sonuc.txt", "w", encoding="utf-8") as f:
    for sutun in sonuclar:  
        f.write(f"\n{sutun} icin hesaplanan degerler:\n")
        istatistikler = sonuclar[sutun]  
        for a in istatistikler:  
            deger = istatistikler[a]  
            f.write(f"{a}: {deger}\n")
