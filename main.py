meme_dict = {
            "LOL" : "komik bir şeye verilen cevap",
            "CRINGE" : "garip ya da utandırıcı bir şey",
            "ROFL" : "bir şakaya karşılık cevap",
            "SHEESH" : "onaylamamak",
            "CREEPY" : "korkunç",
            "AGGRO" : "agresifleşmek/sinirlenmek",
            "GG" : "iyi oyundu"
            "EZ" : "Kolaydı"
            "CHTR": "hileci"
}

for i in range(5):
    word = input("Kelime:")
    if word in meme_dict:
        print(meme_dict[word])
    else:
        print("Bulunamadı...")
