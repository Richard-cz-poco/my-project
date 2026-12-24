while True:
    try:
        children_amount = int(input('Zadejte počet dětí'))
        sweets_amount = int(input('Zadejte počet bonbonů'))
        break
    except:
        print('Chyba! Počet musí být celé čislo')
try:
    num = sweets_amount / children_amount
    print(f"Každé dítě dostane {num} bonbon(ů).")
        
except:
    print('Chyba dělení! Možná přišlo 0 dětí?')
#dopiš výpočet zlomku a zpracování dělení 0