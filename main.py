from abc import ABC, abstractmethod
from datetime import datetime, date


class Auto(ABC):
    def __init__(self, rendszam: str, tipus: str, berleti_dij: int):
        self._rendszam = rendszam
        self._tipus = tipus
        self._berleti_dij = berleti_dij

    @property
    def rendszam(self):
        return self._rendszam

    @property
    def tipus(self):
        return self._tipus

    @property
    def berleti_dij(self):
        return self._berleti_dij

    @abstractmethod
    def info(self):
        pass


class Szemelyauto(Auto):
    def __init__(self, rendszam: str, tipus: str, berleti_dij: int, ferohelyek_szama: int):
        super().__init__(rendszam, tipus, berleti_dij)
        self._ferohelyek_szama = ferohelyek_szama

    def info(self):
        return f"Személyautó | {self.rendszam} | {self.tipus} | {self.berleti_dij} Ft/nap | {self._ferohelyek_szama} fő"


class Teherauto(Auto):
    def __init__(self, rendszam: str, tipus: str, berleti_dij: int, teherbiras: int):
        super().__init__(rendszam, tipus, berleti_dij)
        self._teherbiras = teherbiras

    def info(self):
        return f"Teherautó | {self.rendszam} | {self.tipus} | {self.berleti_dij} Ft/nap | {self._teherbiras} kg"


class Berles:
    def __init__(self, auto: Auto, datum: date):
        self._auto = auto
        self._datum = datum

    @property
    def auto(self):
        return self._auto

    @property
    def datum(self):
        return self._datum

    def info(self):
        return f"{self.auto.rendszam} | {self.auto.tipus} | {self.datum} | {self.auto.berleti_dij} Ft"


class Autokolcsonzo:
    def __init__(self, nev: str):
        self._nev = nev
        self._autok = []
        self._berlesek = []

    @property
    def nev(self):
        return self._nev

    def auto_hozzaadasa(self, auto: Auto):
        self._autok.append(auto)

    def auto_kereses(self, rendszam: str):
        for auto in self._autok:
            if auto.rendszam.upper() == rendszam.upper():
                return auto
        return None

    def datum_ervenyes(self, datum: date):
        return datum >= date.today()

    def auto_elerheto(self, rendszam: str, datum: date):
        for berles in self._berlesek:
            if berles.auto.rendszam.upper() == rendszam.upper() and berles.datum == datum:
                return False
        return True

    def auto_berlese(self, rendszam: str, datum: date):
        auto = self.auto_kereses(rendszam)

        if auto is None:
            raise ValueError("Nincs ilyen rendszámú autó.")

        if not self.datum_ervenyes(datum):
            raise ValueError("A bérlési dátum nem lehet múltbeli.")

        if not self.auto_elerheto(rendszam, datum):
            raise ValueError("Ez az autó ezen a napon már foglalt.")

        uj_berles = Berles(auto, datum)
        self._berlesek.append(uj_berles)

        return auto.berleti_dij

    def berles_lemondasa(self, rendszam: str, datum: date):
        for berles in self._berlesek:
            if berles.auto.rendszam.upper() == rendszam.upper() and berles.datum == datum:
                self._berlesek.remove(berles)
                return True

        raise ValueError("Nem található ilyen bérlés.")

    def berlesek_listazasa(self):
        return self._berlesek

    def autok_listazasa(self):
        return self._autok


def datum_bekerese():
    datum_szoveg = input("Add meg a dátumot ÉÉÉÉ-HH-NN formátumban: ")

    try:
        return datetime.strptime(datum_szoveg, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Hibás dátumformátum. Helyes formátum: ÉÉÉÉ-HH-NN")


def kezdeti_adatok():
    kolcsonzo = Autokolcsonzo("BestCar Autókölcsönző")

    auto1 = Szemelyauto("ABC-123", "Toyota Corolla", 15000, 5)
    auto2 = Szemelyauto("DEF-456", "Opel Astra", 12000, 5)
    auto3 = Teherauto("GHI-789", "Ford Transit", 25000, 1200)

    kolcsonzo.auto_hozzaadasa(auto1)
    kolcsonzo.auto_hozzaadasa(auto2)
    kolcsonzo.auto_hozzaadasa(auto3)

    mai_nap = date.today()

    kolcsonzo.auto_berlese("ABC-123", mai_nap)
    kolcsonzo.auto_berlese("DEF-456", mai_nap)
    kolcsonzo.auto_berlese("GHI-789", mai_nap)
    kolcsonzo.auto_berlese("ABC-123", date(2026, 5, 24))

    return kolcsonzo


def menu():
    kolcsonzo = kezdeti_adatok()

    while True:
        print(f"\n--- {kolcsonzo.nev} ---")
        print("1. Autók listázása")
        print("2. Autó bérlése")
        print("3. Bérlés lemondása")
        print("4. Bérlések listázása")
        print("0. Kilépés")

        valasztas = input("Választás: ")

        try:
            if valasztas == "1":
                print("\nElérhető autók:")
                for auto in kolcsonzo.autok_listazasa():
                    print(auto.info())

            elif valasztas == "2":
                rendszam = input("Add meg a bérelni kívánt autó rendszámát: ")
                datum = datum_bekerese()
                ar = kolcsonzo.auto_berlese(rendszam, datum)
                print(f"Sikeres bérlés. Fizetendő összeg: {ar} Ft")

            elif valasztas == "3":
                rendszam = input("Add meg a lemondandó bérlés rendszámát: ")
                datum = datum_bekerese()
                kolcsonzo.berles_lemondasa(rendszam, datum)
                print("A bérlés sikeresen lemondva.")

            elif valasztas == "4":
                berlesek = kolcsonzo.berlesek_listazasa()

                if not berlesek:
                    print("Jelenleg nincs aktív bérlés.")
                else:
                    print("\nAktuális bérlések:")
                    for berles in berlesek:
                        print(berles.info())

            elif valasztas == "0":
                print("Kilépés...")
                break

            else:
                print("Érvénytelen menüpont.")

        except ValueError as hiba:
            print(f"Hiba: {hiba}")


if __name__ == "__main__":
    menu()