# Devo creare programma semplice in cui devo inserire le spese e le entrate dello user e dargli le varie differenze di quanto gli rimane
# Fare un menu decente e leggibile senza doverci perdere l'anima
def main():
    ents = []
    spes = []
    
    
    
    def menu():
        print("""
            Benvenuto nel suo gestore!
             Che cosa desidera fare?
                    ---
             Aggiungere Entrata: 1
              Aggiungere Spesa: 2
        Visualizzare le Proprie Transazioni: 3
        Visualizzare il Proprio Bilancio: 4
            Chiudere il Gestore: 5        
        """)

    def match():
        while True:
            choice = input(">")
            match choice:
                case "1":
                    while True:
                        ent= input("Inserire l'importo dell'entrata: ")
                        try:
                            ent = float(ent)
                            ents.append(ent)
                            break
                        except:
                                print("Importo non Valido! Riprovare.")
                    break
                
                case "2":
                    while True:
                        spe= input("Inserire l'importo della Spesa: ")
                        try:
                            spe = float(spe)
                            spes.append(spe)
                            break
                        except:
                            print("Importo non Valido! Riprovare.")
                    break
                
                case "3":
                    print("Transazioni Passate:", spes)
                
                case "4":
                    print("Il Bilancio è:", tot)
                
                case "5":
                    print("Arrivederci e Buona Giornata!")
                    return False
                
                case _:
                    print("Operazione Scelta Non Valida! Riprovare.")
                    
                    

    while True:
        tot = sum(ents) - sum(spes)
        
        menu()

        if match() == False:
            break
    print(ents, spes, tot)
main()
