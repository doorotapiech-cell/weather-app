import pandas as pd

df = pd.read_csv("mieszkancy.csv")

a1 = df.head(5)


a2 = df.shape

df.info()

a3 = df["wiek"].mean()


a4=df[df["dochod_miesieczny"] >6000]

a5=df[df["miasto"] =="Kraków"]


a6 = df["miasto"].value_counts()


a7 = df.groupby("miasto")["dochod_miesieczny"].mean()

a8 = df.nlargest(5,"dochod_miesieczny")[["imie","nazwisko","dochod_miesieczny"]]

df["czy_ma_dzieci"] = df["liczba_dzieci"]>0]
