import matplotlib.pyplot as plt

def cokoliv(circle_1, circle_2):
    fig, ax = plt.subplots()  # připravení okna pro vykreslení

    circle_1 = plt.Circle((circle_1["x"], circle_1["y"]), circle_1["r"], fill=False, color="blue")  # vytvoření kružnice
    ax.add_patch(circle_1)  # přidání kružnice do okna

    ax.set_xlim(-5, 5) # nastavení rozsahu os, aby bylo vidět celý graf
    ax.set_ylim(-5, 5)

    circle_2 = plt.Circle((circle_2["x"], circle_2["y"]), circle_2["r"], fill=False, color="blue")  # vytvoření kružnice
    ax.add_patch(circle_2)  # přidání kružnice do okna

    ax.set_xlim(-10, 10)  # nastavení rozsahu os, aby bylo vidět celý graf
    ax.set_ylim(-10, 10)

    ax.set_aspect("equal")  # nastavení stejného poměru os, aby kružnice vypadala jako kruh
    plt.show()  # zobrazení okna s kružnicí

circle_1 = {"x": 0, "y": 0, "r": 2}
circle_2 = {"x": 3, "y": 0, "r": 1}

cokoliv(circle_1,circle_2)