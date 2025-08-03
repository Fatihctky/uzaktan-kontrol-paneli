import random
import time

class kumanda():

    def __init__(self,tv_durum="kapalı",tv_ses=0,kanal_listesi=["Trt"],kanal="Trt"):

        self.tv_durum= tv_durum

        self.tv_ses= tv_ses

        self.kanal_listesi=kanal_listesi

        self.kanal=""
    
    def tv_ac(self):

        if (self.tv_durum=="Açık"):
            print("Televizyon zaten açık durumda.")

        else:
            print("Televizyon açılıyor...")
            self.tv_durum = "Açık"

    def tv_kapat(self):

        if (self.tv_durum=="kapalı"):
            print("Televizyon zaten kapalı durumda.")

        else:
            print("Televizyon kapanıyor...")
            sel.tv_durum="kapalı"


    def ses_ayarları(self):


        while True:
            cevap=input("sesi Azalt: '<'\nsesi Arttır: '>'\nÇıkış:çıkış ")

            if (cevap=="<"):
                if (self.tv_ses !=0):

                    self.tv_ses-=1
                    print("ses:",self.tv_ses)
            elif (cevap==">"):
                 if (self.tv_ses!=32):

                    self.tv_ses +=1
                    print("ses:",self.tv_ses)

            else:
                print("ses güncellendi:",self.tv_ses)
                break

    def kanal_ekle(self,kanal_ismi):
        print("kanal ekleniyor...")
        time.sleep(1)

        self.kanal_listesi.append(kanal_ismi)
        print("kanal eklendi")


    def rastgele_kanal(self):
        ratgele=random.randint(0,len(self.kanal_listesi)-1)

        self.kanal=self.kanal_listesi[rastgele]

        print("şu anki kanal:",self.kanal)


    def __len__(self):

        return len(self.kanal_listesi)
    
    def __str__(self):

        return "Tv Durumu: {}\nTv Ses: {}\nKanal Listesi: {}\n".format(self.tv_durum,self.tv_ses,self.kanal_listesi,self.kanal)
    
kumanda= kumanda()

print("""
  Kumanda Uygulaması

  1. TV Aç
  2. TV Kapat 
  3. Ses Ayarları
  4. Kanal Ekle
  5. Kanal Sayısı Öğrenme
  6. Rastgele Kanala Geçme
  7. Televizyon Bilgileri

  Çıkmak için 'j' ye basın. 
       """)


while True:

    işlem=input("işlemi seçiniz:")

    if (işlem=="q"):
        print("program sonlandırılıyor...")
        break

    elif (işlem=="1"):
        kumanda.tv_ac()
    elif(işlem=="2"):
        kumanda.tv_kapat()
    elif(işlem=="3"):
        kumanda.ses_ayarları()
    elif(işlem=="4"):
        kanal_isimleri= input("kanal isimlerini virgül ile ayırarak girin:")

        kanal_listesi=kanal_isimleri.split(",")

        for eklenecekler in kanal_listesi:
            kumanda.kanal_ekle(eklenecekler)
    elif(işlem=="5"):
        print("kanal sayısı:",len(kumanda))

    elif(işlem=="6"):
        kumanda.rastgele_kanal
    elif(işlem=="7"):
        print(kumanda)
    
    else:
        print("geçersiz işlem....")

