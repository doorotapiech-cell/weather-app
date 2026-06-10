from struct import pack

import pandas as pd

df = pd.read_csv("airbnb.csv")

# sprawdzenie rozmiaru danych (wiersze,kolumny)
a1 = df.shape

# podejrzenie pierwszych rekordów (3)
a2 = df.head(3)
# podejrzenie ostatnich rekordów (domyslnie 5)
a3 = df.tail()

# lista kolumn
a4 = df.columns

# informacje o typach danych
# df.info()

# statystyki liczbowe
a5 = df[["rating","price","guests"]].describe()

# statystyki dla tekstów
a6 = df.describe(include="string")

# sprawdzanie braków danych
a7 = df.isna().sum()

# usunięcie niepotrzebnej kolumny
df = df.drop(columns="Unnamed: 0")

# zmiana nazw kolumn
df = df.rename(
    columns={
        "hourse_rules": "house_rules",
        "toiles": "toilets"
    }
)

# wybór jednej kolumny
a8 = df["price"]

# wybór wielu kolumn
a9 = df[["name","country","price","rating"]]


#filtorawanie ofert z danego kraju
a10=df[df["country"]=="India"]
a11=df[df["price"] <5000]

a12=df[
    (df["country"] =="Italy") &
    (df["price"] <10000) &
    (df["guests"]) >= 4
]

#sortowanie po cenie rosnaco
a13 = df.sort_values(by="price")

    #WYBIERAM KOLUMNY KTORE CHCE WYSWIETLIC
    #print(a13[["name", "price"]])

    #WYBIERAM WIERSZ
    #print(a13.iloc[0])

# top 10 najdrozszych
a14 = df.nlargest(10,"price")[["name","country","price"]]
a15 = df.sort_values(by="price",ascending=False).iloc[0:10][["name","country","price"]]

#liczba ofert w każdym kraju
#pd.set_option("display.max_rows", None)
#pd.set_option("display.max_columns", None)

a16 = df["country"].value_counts()
a17 = df.groupby("country")["price"].mean()

#średnia, min i max ceny wg kraju
a18 = df.groupby("country")["price"].agg([
    "mean","min", "max", "count"
])

#średnie ceny  zaokrągleniem
a19 = df.groupby("country")["price"].mean().round(1)

#zamiana rating na liczne, Nan jesli nie da sie przekonwertowac - dzieki coerce
df["rating_num"] = pd.to_numeric(df["rating"], errors="coerce")
#print(df["rating_num"])

#nowaa kolumna - cena za osobe
df["price_per_guest"] = df["price"]/df["guests"]

#oferty przyjazne zwierzetom
df["pets_allowed"]=df["amenities"].str.contains("PETS ALLOWED", case=False)
df["has_pool"]=df["amenities"].str.contains("Pool", case=False)

is_villa = df["name"].str.contains("Villa", case=False)

a20=df["address"].str.split(",",expand=True)

df["city"]=df["address"].str.split(",").str[1]
#print(df[["city","address"]])


#duplikaty
#12805
#df = df.drop_duplicates()
#print(df)

#unikaty
a21= df["country"].unique()

# uzupełnianie brakującej wartości
df["checkin"] = df["checkin"].fillna("Brak informacji")
df["checkout"] = df["checkout"].fillna("Brak informacji")

print(df.info())

# usuwanie wierszy z brakami w wybranej kolumnie
df_without_host = df.dropna(subset=["host_name"])

# MINI SKRYPT

df = pd.read_csv("airbnb.csv")

df = df.drop(columns="Unnamed: 0")

df = df.rename(
    columns={
        "hourse_rules": "house_rules",
        "toiles": "toilets"
    }
)

df["rating_num"] = pd.to_numeric(df["rating"], errors="coerce")

df["checkin"] = df["checkin"].fillna("Brak informacji")
df["checkout"] = df["checkout"].fillna("Brak informacji")

df["city"] = df["address"].str.split(",").str[1]

df["price_per_guest"] = df["price"] / df["guests"]

df["pets_allowed"] = df["amenities"].str.contains("PETS ALLOWED", case=False)
df["has_pool"] = df["amenities"].str.contains("Pool", case=False)

df.to_csv("cleaned_airbnb.csv", index=False)


# MINI SKRYPT CZYSZCZĄCY

df = pd.read_csv("airbnb.csv")

df = df.drop(columns="Unnamed: 0")

#usunięcie pustych wierszy i kolumn
df = df.dropna(how="all")
df = df.dropna(how="all", axis=1)

#zamiana typowych tekstów "braków" na NaN
braki = [""," ", "brak","BRAK","Brak","n/d","None"]

df = df.replace(braki, np.nan)

#ujednolicenie nazw kolumn
df.columns = (
    df.columns
        .str.strip()
        .str.lower()
        .str.replace("", " ")
        .str.replace(".", "-")
)

#zamieniam id na wartość tekstową
df["id"] = df["id"].astype("string").str.strip()

df = df.rename(
    columns={
        "hourse_rules": "house_rules",
        "toiles": "toilets"
    }
)

df["rating_num"] = pd.to_numeric(df["rating"], errors="coerce")

df["checkin"] = df["checkin"].fillna("Brak informacji")
df["checkout"] = df["checkout"].fillna("Brak informacji")

df["city"] = df["address"].str.split(",").str[1]

df["price_per_guest"] = df["price"] / df["guests"]

df["pets_allowed"] = df["amenities"].str.contains("PETS ALLOWED", case=False)
df["has_pool"] = df["amenities"].str.contains("Pool", case=False)

df.to_csv("cleaned_airbnb.csv", index=False)