De bedoeling is om code te bouwen waarin een student met een client programma probeert in te loggen op een webserver, waarna je als reactie krijgt dat het wachtwoord wel of niet klopt.
Bedeling is om de werking van een timing attack te onderzoeken.
Een Timing Attack is een vorm van Side-Channel Attack waarbij de responstijd van de server gebruikt wordt om letter voor letter een wachtwoord te kraken. 
De website die het password controleert doet dat ongeveer zo:
--------
def check_password(actual_password, provided_password):
    if len(provided_password) == len(actual_password):
        for i in range(len(provided_password)):
            if provided_password[i] != actual_password[i]:
                return("Incorrect password. Access Denied.")
        return("Password correct. Access Granted.")
    else:
        return("Incorrect password. Access Denied.")
--------
De functie gaat karakter voor karakter het gegeven wachtwoord bij langs en kijkt of het overeenkomt met het daadwerkelijke wachtwoord. Zodra die een verkeerd karakter tegenkomt eindigt de functie en wordt de toegang geweigerd; pas als alle karakters zijn gecheckt wordt de toegang verleend.

Dit betekent dus dat hoe meer karakters (op een rij, vanaf het eerste karakter) juist zijn, hoe vaker de loop wordt herhaald, en dus hoe langer het duurt voor de functie een antwoord teruggeeft! 

opdracht 1.
a. Bouw een simpele webserver die invulling geeft aan de functies zoals beschreven in client.py. Dus die de aanroepen client_connect en call_server goed afhandelt.
Ga er vanuit dat de server het password controleert op een manier zoals hierboven beschreven, waarbij:
- een langer wachtwoord langer duurt om te checken. Bouw dus een vertraging in van zeg 10 milliseconden op het moment dat een volgend karakter in de loop wordt getest
- een wachtwoord alléén uit kleine letters en cijfers bestaat

b. testen:
- verzin en gebruik 20 usernaam/wachtwoord combinaties die werken (en dus door de webserver worden goedgekeurd), allemaal met verschillende wachtwoordlengtes (van bijvoorbeeld 4 tot 23 lengte)

eisen:
- richt een git omgeving in
- maak een python virtual environment en activeer deze
- bouw de webserver in python
- hou het simpel, barebone, niet meer code inbouwen dan nodig, maar wel basis foutafhandeling.
- test de webserver, door client.py te gebruiken en 100 username/password combinaties uit te proberen, waarvan er 5 juist zijn.

