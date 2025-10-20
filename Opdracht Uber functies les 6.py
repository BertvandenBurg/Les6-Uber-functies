# 1. Maak eerst een dictionary aan van de verschillende diensten.
# 2. Zorg dat de gebruiker uit 1 van de 3 diensten kan kiezen.
# Maak dit mogelijk aan de hand van een keuzemenu met input scherm.
# 3. Geef de gebruiker de mogelijkehijd het aantal km's op te voeren.
#  Zorg dat dit kan middels een input scherm voor het aantal km's.

uber_dienst = {
        "Uber Black": 2.00,
        "Uber Van": 3.50,
        "Uber X": 1.50
    }

print('Welkom bij de uber app! Kies hier het type Uber:\n')

while True:
    print('Kies 1 voor Uber Black')
    print('Kies 2 voor Uber Van')
    print('Kies 3 voor Uber X')

    uber_keuze = int(input('\nVoer het nummer van uw keuze in: '))

    if uber_keuze == 1:
        prijs = uber_dienst['Uber Black']
        break
    elif uber_keuze == 2:
        prijs = uber_dienst['Uber Van']
        break
    elif uber_keuze == 3:
        prijs = uber_dienst['Uber X']
        break
    else:
        print('Verkeerde invoer! Voer keuze 1, 2 of 3 in\n')

while True:
    try:
        aantal_km = int(input('\nVoer het aantal km van uw rit in: '))
        break
    except ValueError:
        print('Ongeldige invoer! Voer alleen cijfers in voor het aantal kilometers.')

ritprijs = prijs * aantal_km

if uber_keuze == 1:
    print(f'U heeft de Uber Black gekozen. De kosten van uw rit van {aantal_km} km zijn €{ritprijs:.2f}')
elif uber_keuze == 2:
    print(f'U heeft de Uber Van gekozen. De kosten van uw rit van {aantal_km} km zijn €{ritprijs:.2f}')
elif uber_keuze == 3:
    print(f'U heeft de Uber X gekozen. De kosten van uw rit van {aantal_km} km zijn €{ritprijs:.2f}')

# idee van chatgpt
# 🚖 Uber applicatie
# --------------------------
# Pseudocode (stappenplan):
# 1. Maak een dictionary met Uber-diensten en prijzen per km.
# 2. Laat gebruiker een dienst kiezen (valideer invoer).
# 3. Vraag het aantal kilometers op (valideer invoer).
# 4. Bereken ritprijs.
# 5. Geef resultaat terug.
# 6. Vraag eventueel of gebruiker opnieuw wil boeken.

# Dictionary met diensten
uber_diensten = {
    1: ("Uber Black", 2.00),
    2: ("Uber Van", 3.50),
    3: ("Uber X", 1.50)
}


def get_user_choice():
    """Laat de gebruiker een geldige Uber-dienst kiezen en geef naam + prijs terug."""
    while True:
        print("\n🚘 Kies het type Uber:")
        for nummer, (naam, prijs) in uber_diensten.items():
            print(f"{nummer}. {naam} (€{prijs:.2f} per km)")

        try:
            keuze = int(input("\nVoer het nummer van uw keuze in: "))
            if keuze in uber_diensten:
                return uber_diensten[keuze]
            else:
                print("❌ Ongeldige keuze. Kies 1, 2 of 3.")
        except ValueError:
            print("❌ Ongeldige invoer. Voer een getal in.")


def get_kilometers():
    """Vraag een geldig aantal kilometers op en geef dit terug."""
    while True:
        try:
            km = float(input("\nVoer het aantal kilometers van uw rit in: "))
            if km > 0:
                return km
            else:
                print("❌ Kilometer moet groter dan 0 zijn.")
        except ValueError:
            print("❌ Ongeldige invoer. Voer een getal in.")


def calculate_cost(price_per_km, km):
    """Bereken de totale kosten van de rit."""
    return price_per_km * km


def main():
    print("👋 Welkom bij de Uber app!")

    while True:
        # 1. Dienst kiezen
        dienst_naam, prijs_per_km = get_user_choice()

        # 2. Kilometers opvragen
        kilometers = get_kilometers()

        # 3. Kosten berekenen
        totaal_prijs = calculate_cost(prijs_per_km, kilometers)

        # 4. Resultaat tonen
        print(f"\n✅ U heeft gekozen voor {dienst_naam}.")
        print(f"📍 Aantal kilometers: {kilometers} km")
        print(f"💰 Totale kosten: €{totaal_prijs:.2f}")

        # 5. Vraag of gebruiker opnieuw wil boeken
        opnieuw = input("\nWilt u nog een rit boeken? (ja/nee): ").lower()
        if opnieuw != "ja":
            print("👋 Bedankt voor het gebruiken van de Uber app!")
            break


# Start het programma
if __name__ == "__main__":
    main()
