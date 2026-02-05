import time #laver en timer så jeg kan måle hvor lang tid det tager
import networkx as nx 
import matplotlib.pyplot as plt #networkx og matplot bliver brugt til at opbygge, visalusere og tegne grafen
 

start_time = time.time() #starter timeren

class Graph: # jeg laver en class til min graf
    def __init__(self): # denne funktion er hvad min graf indeholder
        self.nabo_liste = {}
 
    def tilføj_knude(self, value): # min første funktion lader mig tilføje knuder ved at indsætte dem i min liste
        if value not in self.nabo_liste:
            self.nabo_liste[value] = []
 
    def tilføj_kant(self, fra_knude, til_knude, vægt=1): # min anden funktion lader mig tilføje kanter mellem to knuder, og give dem en vægt
        self.nabo_liste[fra_knude].append((til_knude, vægt))
        self.nabo_liste[til_knude].append((fra_knude, vægt))
 
    def korteste_sti(self, start, slut):
        afstande = {knude: float('inf') for knude in self.nabo_liste} # en variabel til at gemme den korteste kendte afstand
        forgænger = {knude: None for knude in self.nabo_liste} # jeg gemmer kun den forige knude i stien til alle knude, denne variabel bruges til at genskabe den sti
        besøgt = set() # en variabel for alle knuder der er besøgt

        afstande[start] = 0

        def dijkstra_rekursiv(aktuel_knude): # jeg har lavet algoritmen med en rekursiv funktion, så den behandler en knude ad gangen og kalder sig selv på den næste
            if aktuel_knude == slut: # her er min betingelse for at stoppe loopet, hvis den er nået slutningen
                return

            besøgt.add(aktuel_knude) # her siger jeg at knuden er besøgt

            for nabo, vægt in self.nabo_liste[aktuel_knude]: # i dette forloop checker den alle naboer og finder den korteste sti
                ny_afstand = afstande[aktuel_knude] + vægt
                if ny_afstand < afstande[nabo]:
                    afstande[nabo] = ny_afstand # derefter opdatere den afstanden og forgængeren med den korteste afstand
                    forgænger[nabo] = aktuel_knude

            næste_knude = None
            mindste_afstand = float('inf')

            for knude in afstande: # det er dijkstras algoritme er, den vælger her den ubesøgte knude med den korteste afstand
                if knude not in besøgt and afstande[knude] < mindste_afstand:
                    mindste_afstand = afstande[knude]
                    næste_knude = knude

            if næste_knude is not None: # her er så mit rekursive kald der går tilbage fra starten med den næste knude
                dijkstra_rekursiv(næste_knude)

        dijkstra_rekursiv(start) # kalder funktionen på min start knude

        sti = [] # listevariabel til stien
        knude = slut
        while knude is not None:
            sti.append(knude) # i denne funktion starter jeg ved slut knuden og går bagud med forgænger variablen
            knude = forgænger[knude]

        sti.reverse()# derefter vender jeg stien om så den går fra start til slut
        return sti, afstande[slut] # og her giver jeg så svaret tilbage til hvor der blev kaldt
    
 
    def vis_graf(self, sti=None): # her laver jeg og viser grafen
        graf = nx.Graph() # jeg laver en tom graf til visulasering

        for knude, naboer in self.nabo_liste.items(): # her går koden igennem alle naboerne og indsætter hver kant i grafen sammen med vægten
            for nabo, vægt in naboer:
                graf.add_edge(knude, nabo, weight=vægt)


        placering = nx.spring_layout(graf, seed=22) # her indsætter jeg et seed så grafen ser ens ud hver gang

        nx.draw( # her tegner koden alle knuderne, deres navne og gør skriften fed og tydelig
            graf,
            placering,
            with_labels=True,
            node_size=1800,
            node_color="#a6cee3",
            font_weight="bold"
        )

        vægte = nx.get_edge_attributes(graf, "weight") # den henter alle vægtene
        nx.draw_networkx_edge_labels(graf, placering, edge_labels=vægte) # viser alle vægtene ud fra hver kant

        if sti is not None:
            markerede_kanter = [(sti[i], sti[i + 1]) for i in range(len(sti) - 1)] # her omdanner jeg stien til en liste af kanter
            nx.draw_networkx_edges( # og her tegner koden så stien rød så den er tydelig
                graf,
                placering,
                edgelist=markerede_kanter,
                width=3,
                edge_color="red"
            )

        plt.show() # og her til sidst viser den grafen


 
g = Graph() # her kalder jeg min graph class fra toppen
 
knudeliste = {"A", "B", "C", "D", "E", "F", "G", "H", "S"} # en liste af alle mine knuder
for k in knudeliste: # her tilføjer koden alle knuder til grafen
    g.tilføj_knude(k)

forbindelser = [ # en liste af alle kanter og deres vægt
    ("S", "H", 5),
    ("S", "C", 3),
    ("H", "E", 1),
    ("C", "E", 1),
    ("C", "D", 2),
    ("B", "G", 2),
    ("G", "A", 1),
    ("G", "F", 1),
    ("F", "E", 2),
    ("F", "D", 1),
    ("A", "D", 5)
]

for fra, til, vægt in forbindelser: # her tilføjer koden de kanter og vægte til grafen
    g.tilføj_kant(fra, til, vægt)
 
 
resultat_sti, samlet_afstand = g.korteste_sti("S", "B") # det er her koden kalder dijkstras algoritme oppe fra korteste_sti funktionen
print( # her printer jeg resultatet
    f"Den korteste rute fra S til G er {resultat_sti} "
    f"med en afstand på {samlet_afstand}"
)

slut_tid = time.time() # timeren slutter
tid = slut_tid - start_time # tiden bliver beregnet og gemmes
print(f"Programmet kørte i {tid:.8f} sekunder") # tiden bliver vist i sekunder med 2 decimaler
 
g.vis_graf(sti=resultat_sti) # her sender koden den beregnede sti til visualisering og tegner grafen
 
