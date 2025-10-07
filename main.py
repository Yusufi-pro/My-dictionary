meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            'OVERTHİNK': 'bir şeyi gereğinden fazla düşünmek',
            'NPC': 'kalıplı, kendi fikri yokmuş gibi'
            }

word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print('Böyle bir kelime yok.')
