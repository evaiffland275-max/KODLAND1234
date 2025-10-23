meme_dict = {  }  
for i in range(5):
    word = input("Wpisz słowo, którego chcesz dodac (używaj wielkich liter!): ")
    wale = input("Wpisz tumaczenia tego slowa")
    meme_dict[word]=wale
    print(meme_dict)
word = input("Wpisz słowo, którego nie rozumiesz (używaj wielkich liter!): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("nie znam takiego slowa")
