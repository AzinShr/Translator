from deep_translator import GoogleTranslator


language = {"bn": "Bangla",
            "en": "English",
            "ko": "Korean",
            "fr": "French",
            "de": "German",
            "he": "Hebrew",
            "hi": "Hindi",
            "it": "Italian",
            "ja": "Japanese",
            'la': "Latin",
            "ms": "Malay",
            "ne": "Nepali",
            "ru": "Russian",
            "ar": "Arabic",
            "zh": "Chinese",
            "es": "Spanish"
            }

allow = True

while allow:

    user_code = input(f"Please write your desired language code. For more information enter 'options' \n")

    if user_code == "options":
        for code, name in language.items():
            print(f"{code} => {name}")
    elif user_code in language:
        print(f"You have selected {language[user_code]}")
        allow = False
    else:
        print("It's not a valid language code! :(")

while True:
    string = input("Write the text you want to translate: \n To exit the program: 'close'\n")

    if string == "close":
        print("BYE :D")   
        break

    translated = GoogleTranslator(source='auto', target=user_code).translate(string)
    print(f"\n{language[user_code]} translation: {translated}")

  

