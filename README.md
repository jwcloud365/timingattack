# Network Security H7 - Timing Attack Demo

## Opdracht
Dit project demonstreert een timing attack vulnerability in een wachtwoord verificatie systeem.

## Project Setup

### 1. Git Repository
Het project is geïnitialiseerd met git:
```bash
git init
```

### 2. Python Virtual Environment
Een Python virtual environment is aangemaakt en geconfigureerd:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install websockets
```

## Project Bestanden

### server.py
WebSocket server met timing attack vulnerability:
- Luistert op `ws://127.0.0.1:8080`
- 20 gebruikers met wachtwoorden van lengte 4-23
- Implementeert character-by-character wachtwoord controle
- **Vulnerability**: 10ms delay per karakter dat gecontroleerd wordt

### client.py
Client library voor het maken van verbinding met de server:
- `call_server(username, password, variance)` functie
- Verstuurt login pogingen via WebSocket
- Optionele network variance simulatie

### test_server.py
Test script met 100 login pogingen:
- 5 correcte combinaties
- 95 incorrecte combinaties
- Meet response tijden voor timing attack analyse

## Gebruikers Database

De server kent 20 gebruikers met verschillende wachtwoord lengtes:

| Username | Password | Lengte |
|----------|----------|--------|
| user1 | abcd | 4 |
| user2 | test5 | 5 |
| user3 | pass67 | 6 |
| user4 | secure7 | 7 |
| user5 | password | 8 |
| user6 | mysecret9 | 9 |
| user7 | testing123 | 10 |
| user8 | verysecure | 10 |
| user9 | hello12345 | 11 |
| user10 | password1234 | 12 |
| user11 | secure123456 | 13 |
| user12 | testing987654 | 14 |
| user13 | supersecret123 | 15 |
| user14 | mypassword12345 | 16 |
| user15 | verylongpass9876 | 17 |
| user16 | extremelysecure12 | 18 |
| user17 | testingpassword123 | 19 |
| user18 | superlongpassword99 | 20 |
| user19 | veryverysecurepass12 | 21 |
| user20 | thisisaverylongpass456 | 23 |

## Server Uitvoeren

⚠️ **BELANGRIJK**: Start EERST de server voordat je tests uitvoert!

### Optie 1: Met start script (makkelijkst)
```bash
cd /mnt/c/Users/HP/Documents/Python/VSCode/Hanze/NetSec/H7
./start_server.sh
```

### Optie 2: Handmatig

**Terminal 1 - Start de Server:**
```bash
cd /mnt/c/Users/HP/Documents/Python/VSCode/Hanze/NetSec/H7
source venv/bin/activate
python server.py
```

Output:
```
Starting WebSocket server on ws://127.0.0.1:8080
Loaded 20 user accounts
Server is running. Press Ctrl+C to stop.
```

**Terminal 2 - Voer Tests Uit:**

Eerst een snelle test:
```bash
cd /mnt/c/Users/HP/Documents/Python/VSCode/Hanze/NetSec/H7
source venv/bin/activate
python quick_test.py
```

Dan de volledige test suite (100 tests):
```bash
python test_server.py
```

### Individuele Test
Je kunt ook individuele login pogingen testen:
```bash
python -c "from client import call_server; print(call_server('user1', 'abcd'))"
```

### Troubleshooting

**Error: "Could not connect to server"**
- Zorg ervoor dat de server draait (zie Terminal 1)
- Check of poort 8080 vrij is: `netstat -an | grep 8080`

**Error: "UnboundLocalError: local variable 'reply' referenced before assignment"**
- Dit betekent dat de server niet draait
- Start de server eerst in een aparte terminal

## Timing Attack Vulnerability

### Hoe werkt het?
De server controleert wachtwoorden karakter voor karakter:
```python
def check_password(actual_password, provided_password):
    if len(provided_password) == len(actual_password):
        for i in range(len(provided_password)):
            time.sleep(0.010)  # 10ms delay - VULNERABILITY!
            if provided_password[i] != actual_password[i]:
                return "Incorrect password. Access Denied."
        return "Password correct. Access Granted."
```

### Exploitatie
- Elk correct karakter = 10ms extra delay
- Door response tijden te meten kun je karakter voor karakter het wachtwoord achterhalen
- Wachtwoord van 10 karakters:
  - 0 correcte karakters: ~0-10ms
  - 1 correct karakter: ~10-20ms
  - 2 correcte karakters: ~20-30ms
  - etc.

## Test Resultaten

De test suite test:
- **5 correcte login combinaties** (verwachte respons: "Access Granted")
- **95 incorrecte combinaties** (verwachte respons: "Access Denied")

De output toont voor elke test:
- Test nummer
- Status (SUCCESS/DENIED/ERROR)
- Of het een correcte of incorrecte poging was
- Username en password
- Response tijd in milliseconden

## Security Implicaties

Deze vulnerability laat zien waarom:
1. Wachtwoord verificatie altijd **constant-time** moet zijn
2. Timing side-channels serieuze security risico's zijn
3. Zelfs kleine timing verschillen geëxploiteerd kunnen worden

## Beveiliging

Om deze vulnerability te voorkomen:
```python
import hmac

def secure_check_password(actual_password, provided_password):
    # Constant-time comparison
    return hmac.compare_digest(actual_password, provided_password)
```
