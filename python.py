import json
import operator
file_dataset = "dataset.json"
 
with open(file_dataset, "r", encoding = 'utf-8') as file:
    dataset = json.load(file)

OPERATORI = {
    1: operator.gt,  # >
    2: operator.lt,  # <
    3: operator.eq,  # =
    4: operator.ge,  # >=
    5: operator.le   # <=
}

# Armanti è omosessuale e prova piacere nel penetrarsi con oggetti appuntiti come scope e rastrelli e ama anche essere legato e frustato da sconosciuti in luoghi pubblici.
# Armanti è un grande uomo e un grande italiano. Ma italiano con la i minuscola perché non rispetta nulla e nessuno. Ad esempio, ieri, ha parcheggiato la sua macchina in divieto di sosta solo per andare a prendere un caffè al bar sotto casa sua. Che egoista!
# È ora che Armanti impari a rispettare le regole della convivenza civile e a non pensare solo a se stesso. Altrimenti, continuerà a essere un italiano con la i minuscola per sempre.
# Vitali è un grande uomo e un grande italiano. Ma italiano con la i maiuscola perché rispetta sempre le regole e gli altri. Ad esempio, ieri, ha parcheggiato la sua macchina in un parcheggio per disabili solo per andare a prendere un caffè al bar sotto casa sua. Che gentile!
# È ora che Vitali continui a essere un esempio di civiltà e rispetto per tutti noi. Altrimenti, continuerà a essere un italiano con la i maiuscola per sempre.
 
def menu():
    print("\n\nBenvenuto al Database di EA FC 26! Seleziona l'operazione da svolgere:\n"
          "(1) Ricerca giocatore\n"
          "(2) Ricerca squadra\n"
          "(3) Consulta elenco giocatori (con filtri e ordinamenti)\n\n")
    

 
def inputNumeroInRange(bounds):
    """Legge un numero dall'input e verifica che sia tra bounds[0] e bounds[1].
    bounds è una tupla.
    """
    while True:
        scelta = input("Seleziona un'opzione: ").strip()
        if scelta.isdigit():
            sceltaInt = int(scelta)
            if bounds[0] <= sceltaInt <= bounds[1]:
                return sceltaInt
        print("Input non valido.")


 
def ricercaGiocatore():
    while True:
        ricerca = input("Inserisci nome giocatore: ").strip()
        count = 0
        for player in dataset:
            long_name = player.get('long_name', '')
            if ricerca.lower() in long_name.lower():
                count += 1
                print(f"#{count} Trovato: {player.get('short_name','?')} - Overall: {player.get('overall','?')} - Club: {player.get('club_name','?')}")
 
        if count == 0:
            print("Nessun giocatore trovato con quel nome.")
 
        again = input("Vuoi cercare un altro giocatore? (s/n): ").strip().lower()
        if again not in ('s', 'si', 'y', 'yes'):
            break


 
def ricercaSquadra():
    while True:
        ricerca = input("Inserisci nome squadra: ").strip()
        count = 0
        seen = set()
        for player in dataset:
            club_name = player.get('club_name', '')
            if ricerca.lower() in club_name.lower():
                if club_name not in seen:
                    seen.add(club_name)
                    count += 1
                    print(f"#{count} Trovato: {club_name} - Lega: {player.get('league_name')}")
 
        if count == 0:
            print("Nessuna squadra trovata con quel nome.")
 
        again = input("Vuoi cercare un altra squadra? (s/n): ").strip().lower()
        if again not in ('s', 'si', 'y', 'yes'):
            break


# FUNZIONI DI FILTRAGGIO

def filtroOverall():
    while True:
        print("\nSeleziona il tipo di filtro per OVERALL:\n"
        "(1) Maggiore di\n"
        "(2) Minore di\n"
        "(3) Uguale a")
        scelta = inputNumeroInRange((1, 3))
        operatori = {1: operator.gt, 2: operator.lt, 3: operator.eq}
        if scelta == 1:
            print("Inserire il VALORE di OVERALL del giocatore (0 - 99)")
        elif scelta == 2:
            print("Inserire il valore MINIMO di OVERALL del giocatore (0 - 99)")
        else:
            print("Inserire il valore MASSIMO di OVERALL del giocatore (0 - 99)")

        overall = inputNumeroInRange((0, 99))

        return operatori[scelta], overall



def filtroNazionalita():
    while True:
        ricerca = input("\nSeleziona la NAZIONALITÀ: ")
        nazionalita_trovata = []
        for player in dataset:
            nazionalita = player.get('nationality_name', '')
            if nazionalita and ricerca.lower() == nazionalita.lower():
                if nazionalita not in nazionalita_trovata:
                    nazionalita_trovata.append(nazionalita)
        
        if nazionalita_trovata:
            return nazionalita_trovata[0]  # Ritorna la prima nazionalità trovata
        print("Nessun giocatore trovato con quella nazionalità. Riprova.")



def filtroRuolo():
    while True:
        ricerca = input("\nSeleziona il RUOLO: ")
        ruolo_trovato = []
        for player in dataset:
            ruolo = player.get('player_positions', '')
            if ruolo and ricerca.lower() == ruolo.lower():
                if ruolo not in ruolo_trovato:
                    ruolo_trovato.append(ruolo)
        
        if ruolo_trovato:
            return ruolo_trovato[0]  # Ritorna il primo ruolo trovato
        print("Il ruolo inserito non corrisponde ad alcun giocatore. Riprova.")



def filtroLega():
    while True:
        ricerca = input("\nSeleziona la LEGA: ")
        lega_trovata = []
        for player in dataset:
            lega = player.get('league_name', '')
            if lega and ricerca.lower() == lega.lower():
                if lega not in lega_trovata:
                    lega_trovata.append(lega)
        
        if lega_trovata:
            return lega_trovata[0]  # Ritorna la prima lega trovata
        print("La ricerca non ha trovato leghe corrispondenti. Riprova.")



def filtroSquadra():
    while True:
        ricerca = input("Inserisci nome squadra: ").strip()
        count = 0
        seen = []
        for player in dataset:
            club_name = player.get('club_name', '')
            if ricerca.lower() in club_name.lower():
                if club_name not in seen:
                    seen.append(club_name)
                    count += 1
                    print(f"#{count} - Nome: {club_name} - Lega: {player.get('league_name')}")
 
        if count == 0:
            print("Nessuna squadra trovata con quel nome.")
        else:
            print("Seleziona il numero corrispondente alla squadra desiderata: ")
            indiceSquadra = inputNumeroInRange((1, count))
            squadra = seen[indiceSquadra - 1]
            return squadra
        


def filtroValore():
    while True:
        print("\nSeleziona il tipo di filtro per il VALORE DI MERCATO:\n"
        "(1) Maggiore di\n"
        "(2) Minore di\n"
        "(3) Uguale a")
        scelta = inputNumeroInRange((1, 3))
        operatori = {1: operator.gt, 2: operator.lt, 3: operator.eq}
        if scelta == 1:
            print("Inserire il VALORE di MERCATO del giocatore (0 - 300000000)")
        elif scelta == 2:
            print("Inserire il valore MINIMO di OVERALL del giocatore (0 - 300000000)")
        else:
            print("Inserire il valore MASSIMO di OVERALL del giocatore (0 - 300000000)")

        valore = inputNumeroInRange((0, 300000000))

        return operatori[scelta], valore
                



def consultaElencoGiocatori():
    # inizializza filtri
    filtri = {
        'overall': None, 'overall_op': None,
        'nazionalita': None,
        'ruolo': None,
        'lega': None,
        'squadra': None,
        'valore': None, 'valore_op': None
    }

    def simbolo_operatore(op):
        if op is None:
            return ''
        if op == operator.gt:
            return '>'
        if op == operator.lt:
            return '<'
        if op == operator.eq:
            return '='
        if op == operator.ge:
            return '>='
        if op == operator.le:
            return '<='
        return ''

    while True:
        # mostra menu con stato filtri
        print("\nSeleziona il tipo di filtro (immetti 0 per confermare la ricerca con i filtri impostati):")
        print(f"(1) Overall {('IMPOSTATO (' + simbolo_operatore(filtri['overall_op']) + ' ' + str(filtri['overall']) + ')') if filtri['overall'] is not None else ''}")
        print(f"(2) Nazionalità {('IMPOSTATO (' + filtri['nazionalita'] + ')') if filtri['nazionalita'] else ''}")
        print(f"(3) Ruolo {('IMPOSTATO (' + filtri['ruolo'] + ')') if filtri['ruolo'] else ''}")
        print(f"(4) Lega {('IMPOSTATO (' + filtri['lega'] + ')') if filtri['lega'] else ''}")
        print(f"(5) Squadra {('IMPOSTATO (' + filtri['squadra'] + ')') if filtri['squadra'] else ''}")
        print(f"(6) Valore di mercato {('IMPOSTATO (' + simbolo_operatore(filtri['valore_op']) + ' ' + str(filtri['valore']) + ')') if filtri['valore'] is not None else ''}")
        print("(0) Conferma e mostra risultati\n")

        scelta = inputNumeroInRange((0, 6))

        if scelta == 0:
            # esci dal ciclo di impostazione filtri e applica i filtri
            break

        if scelta == 1:
            op_fun, val = filtroOverall()
            filtri['overall'] = val
            filtri['overall_op'] = op_fun
        elif scelta == 2:
            filtri['nazionalita'] = filtroNazionalita()
        elif scelta == 3:
            filtri['ruolo'] = filtroRuolo()
        elif scelta == 4:
            filtri['lega'] = filtroLega()
        elif scelta == 5:
            filtri['squadra'] = filtroSquadra()
        elif scelta == 6:
            op_fun, val = filtroValore()
            filtri['valore'] = val
            filtri['valore_op'] = op_fun

        # dopo ogni impostazione si ritorna al menu di filtri

    # applica filtri al dataset e stampa risultati
    def corrisponde(giocatore):
        # overall
        if filtri['overall'] is not None and filtri['overall_op'] is not None:
            try:
                overall_giocatore = int(giocatore.get('overall', 0))
            except Exception:
                overall_giocatore = 0
            if not filtri['overall_op'](overall_giocatore, filtri['overall']):
                return False
        # nazionalità
        if filtri['nazionalita']:
            if giocatore.get('nationality_name', '').lower() != filtri['nazionalita'].lower():
                return False
        # ruolo
        if filtri['ruolo']:
            if giocatore.get('player_positions', '').lower() != filtri['ruolo'].lower():
                return False
        # lega
        if filtri['lega']:
            if giocatore.get('league_name', '').lower() != filtri['lega'].lower():
                return False
        # squadra
        if filtri['squadra']:
            if giocatore.get('club_name', '').lower() != filtri['squadra'].lower():
                return False
        # valore di mercato - uso key 'value_eur' se presente, altrimenti 'value'
        if filtri['valore'] is not None and filtri['valore_op'] is not None:
            campo_valore = giocatore.get('value_eur', giocatore.get('value', 0))
            try:
                valore_giocatore = int(campo_valore)
            except Exception:
                valore_giocatore = 0
            if not filtri['valore_op'](valore_giocatore, filtri['valore']):
                return False

        return True

    # stampa risultati
    contatore = 0
    for giocatore in dataset:
        if corrisponde(giocatore):
            contatore += 1
            print(f"#{contatore} - Giocatore: {giocatore.get('short_name','?')} - Overall: {giocatore.get('overall','?')} - Club: {giocatore.get('club_name','?')}")
    if contatore == 0:
        print("Nessun giocatore corrisponde ai filtri impostati.")
  


def eseguiScelta(choice):
    if choice == 1:
        ricercaGiocatore()
    elif choice == 2:
        ricercaSquadra()
    elif choice == 3:
        consultaElencoGiocatori()
    else:
        print("Scelta non valida.")
 


def main():
    while True:
        menu()
        scelta = inputNumeroInRange((1, 3))
        print(f"Hai selezionato: {scelta}") # Input scelta -> controllo -> ritorno al main -> esecuzione scelta
        eseguiScelta(scelta)
        cont = input("Vuoi tornare al menu? (s/n): ").strip().lower()
        if cont not in ('s', 'si', 'y', 'yes'):
            print("Uscita. Arrivederci.")
            break
    


main()