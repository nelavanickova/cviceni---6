def load_signal_from_txt(path):
    with open (path, mode= "r") as soubor:
        hodnoty = soubor.read().strip()
        data = []
        slovnik = []
        hodnoty.strip()
        data = hodnoty.split()
        slovnik = [float(x) for x in data]




        print(hodnoty)
        print(slovnik)


if __name__ == "__main__":
    load_signal_from_txt("ekg_signal.txt")