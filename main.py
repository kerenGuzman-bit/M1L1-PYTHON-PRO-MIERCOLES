meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            'ACECINAR': 'Poner al aire una carne o pescado con sal para su conservación.'
            }

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print('Esa palabra aun no la tenemos, pero estamos trabajando en ello')
