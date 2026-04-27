# masalalar13



class Talaba:
    def __init__(self, ism, yosh, kurs):
        self.ism = ism
        self.yosh = yosh
        self.kurs = kurs

    def info(self):
        print(f'ismi: {self.ism}')
        print(f'yoshi: {self.yosh}')
        print(f'kurs: {self.kurs}')

k1 = Talaba("Ali", 20, 2)
k2 = Talaba("Vali", 22, 3)
k1.info()
k2.info()
