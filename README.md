# 🔐 Timing Attack Demonstration

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![WebSocket](https://img.shields.io/badge/WebSocket-Protocol-orange.svg)](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)

> **Educational project demonstrating timing attack vulnerabilities in password verification systems**

Dit project toont aan hoe een character-by-character wachtwoord verificatie kwetsbaar is voor timing attacks, waarbij een aanvaller het wachtwoord karakter voor karakter kan achterhalen door response tijden te meten.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Test Scripts](#test-scripts-overzicht)
- [Security Implications](#security-implicaties)
- [Usage Examples](#usage-examples)
- [Results](#results)
- [Contributing](#contributing)
- [Disclaimer](#disclaimer)
- [License](#license)

## 🎯 Overview

Dit project demonstreert een **timing attack vulnerability** in een wachtwoord verificatie systeem waarbij:
- Een WebSocket server wachtwoorden karakter-voor-karakter controleert
- Elke correcte karakter check voegt **10ms delay** toe aan de response tijd
- Een aanvaller kan dit timing verschil gebruiken om wachtwoorden te kraken
- **36 × lengte** pogingen volstaan (i.p.v. 36^lengte bij brute force)

## ✨ Features

- 🖥️ **WebSocket Server** met opzettelijke timing vulnerability
- 🔍 **5 Test Scripts** van educatief tot professioneel niveau
- 📊 **Statistische Analyse** met mediaan, IQR en confidence scoring
- 📈 **Visualisaties** van timing patterns en correlaties
- 🎓 **Educatieve Documentatie** met code voorbeelden
- 🧪 **20 Test Gebruikers** met wachtwoorden van 4-23 karakters

## 📦 Installation

### Prerequisites

- Python 3.10 of hoger
- pip (Python package manager)
- Git

### Setup

1. **Clone de repository**
```bash
git clone <repository-url>
cd H7
```

2. **Maak virtual environment aan**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Installeer dependencies**
```bash
pip install -r requirements.txt
```

## 🚀 Quick Start

### 1. Start de Server

**Optie A: Met script (aanbevolen)**
```bash
./start_server.sh
```

**Optie B: Handmatig**
```bash
source venv/bin/activate
python server.py
```

Output:
```
Starting WebSocket server on ws://127.0.0.1:8080
Loaded 20 user accounts
Server is running. Press Ctrl+C to stop.
```

### 2. Run een Test

**Basis Demo (30 seconden)**
```bash
python quick_test.py
```

**Wetenschappelijk Bewijs (2 minuten)**
```bash
python quick_test_3.py
```

**Automatische Password Cracker (5-10 minuten)**
```bash
python quick_test_4.py
```

## 📁 Project Structure

```
H7/
├── server.py                      # WebSocket server met timing vulnerability
├── client.py                      # Client library voor server connectie
├── test_server.py                 # Basis functionaliteit test (100 calls)
├── quick_test.py                  # Snelle demo (15 calls)
├── quick_test_2.py                # Lengte analyse (300 calls)
├── quick_test_3.py                # Perfecte correlatie demo (240 calls)
├── quick_test_4.py                # Auto cracker v1 (~1,600 calls/user)
├── quick_test_5.py                # Auto cracker v2 met statistiek
├── start_server.sh                # Server start script
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore rules
└── README.md                      # Deze documentatie
```

## 🎓 Opdracht

Dit project is gemaakt voor de Network Security H7 opdracht met de volgende requirements:
- ✅ Git repository geïnitialiseerd
- ✅ Python virtual environment
- ✅ WebSocket server met timing vulnerability
- ✅ 20 gebruikers met wachtwoorden lengte 4-23
- ✅ 10ms delay per karakter check
- ✅ Test suite met 100 login pogingen
- ✅ Alleen lowercase letters en cijfers

---

## 👥 Gebruikers Database

De server bevat 20 test gebruikers met verschillende wachtwoord lengtes:

<details>
<summary>📝 Klik om alle gebruikers te zien</summary>

| Username | Password | Lengte |
|----------|----------|--------|
| user1 | `abcd` | 4 |
| user2 | `test5` | 5 |
| user3 | `pass67` | 6 |
| user4 | `secure7` | 7 |
| user5 | `password` | 8 |
| user6 | `mysecret9` | 9 |
| user7 | `testing123` | 10 |
| user8 | `verysecure` | 10 |
| user9 | `hello12345` | 11 |
| user10 | `password1234` | 12 |
| user11 | `secure123456` | 13 |
| user12 | `testing987654` | 14 |
| user13 | `supersecret123` | 15 |
| user14 | `mypassword12345` | 16 |
| user15 | `verylongpass9876` | 17 |
| user16 | `extremelysecure12` | 18 |
| user17 | `testingpassword123` | 19 |
| user18 | `superlongpassword99` | 20 |
| user19 | `veryverysecurepass12` | 21 |
| user20 | `thisisaverylongpass456` | 23 |

</details>

---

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

---

## 🔬 Hoe de Timing Attack Werkt

### De Vulnerability

De server controleert wachtwoorden **karakter-voor-karakter**:

```python
def check_password(actual_password, provided_password):
    if len(provided_password) == len(actual_password):
        for i in range(len(provided_password)):
            time.sleep(0.010)  # 10ms delay - VULNERABILITY!
            if provided_password[i] != actual_password[i]:
                return "Incorrect password. Access Denied."  # Early return!
        return "Password correct. Access Granted."
```

### De Exploit

1. **Early Return Leak**: Zodra een verkeerd karakter wordt gevonden, stopt de functie
2. **Timing Difference**: Meer correcte karakters = meer loop iteraties = langere tijd
3. **Meetbaar Patroon**:
   ```
   0 correcte chars: ~10ms   (1 iteratie)
   1 correct char:   ~20ms   (2 iteraties)
   2 correcte chars: ~30ms   (3 iteraties)
   ```

### Attack Strategie

```
Voor elke positie in het wachtwoord:
  Voor elk mogelijk karakter (a-z, 0-9):
    Test wachtwoord = [known_chars] + [test_char] + [padding]
    Meet response tijd
    Karakter met LANGSTE tijd = correct karakter
```

**Resultaat:** 36 × lengte pogingen i.p.v. 36^lengte (brute force)

---

## Test Scripts Overzicht

### test_server.py - Basis Functionaliteit Test
**Doel:** Valideer de correcte werking van de server met 100 diverse login pogingen.

**Wat het doet:**
- Test **5 correcte login combinaties** (verwachte respons: "Access Granted")
- Test **95 incorrecte combinaties** (verwachte respons: "Access Denied")
- Valideert dat de server correct reageert op valide en invalide credentials

**Output:**
- Test nummer en status (✓ SUCCESS / ✗ DENIED / ! ERROR)
- Indicatie of het een [CORRECT] of [WRONG] attempt was
- Username, password en response tijd in milliseconden
- Samenvatting met success rate

**Gebruik:**
```bash
python test_server.py
```

---

### quick_test.py - Snelle Connectivity & Timing Demo
**Doel:** Snelle check of de server werkt en een eerste demonstratie van de timing attack vulnerability.

**Wat het doet:**
1. Test 3 basis scenarios:
   - Correcte login (user1, abcd)
   - Incorrecte login (user1, wrong)
   - Onbekende gebruiker (unknown, test)

2. **Timing Attack Demonstratie**: Test 5 wachtwoorden met verschillende aantallen correcte karakters:
   - 'x123' (0 correct) → ~13-14ms
   - 'a123' (1 correct) → ~24ms (+10ms)
   - 'ab12' (2 correct) → ~34ms (+10ms)
   - 'abc1' (3 correct) → ~44ms (+10ms)
   - 'abcd' (4 correct) → ~45ms (+10ms)

**Output:**
- Response tijden tonen duidelijk het ~10ms patroon per correct karakter
- Visuele demonstratie van de timing vulnerability

**Gebruik:**
```bash
python quick_test.py
```

**Verwacht resultaat:** Elk correct karakter voegt ~10ms toe aan response tijd.

---

### quick_test_2.py - Wachtwoordlengte Analyse
**Doel:** Analyseer de relatie tussen wachtwoordlengte en response tijd met 300 gecontroleerde metingen.

**Wat het doet:**
- Test **10 calls** voor elke wachtwoordlengte van **1 tot 30 karakters**
- Gebruikt **random wachtwoorden** (niet correct startend)
- Berekent gemiddelde, minimum en maximum response tijd per lengte
- Statistische analyse: correlatie, spreiding, incrementen

**Output:**
1. **Resultaten tabel**: Gemiddelde tijd per lengte met min/max waarden
2. **Analyse sectie**:
   - Gemiddelde tijd toename per extra karakter
   - Vergelijking met verwachte 10ms per karakter
3. **ASCII visualisatie**: Grafiek van response tijd vs lengte
4. **Statistische samenvatting**:
   - Totaal aantal calls (300)
   - Overall statistieken
   - Correlatie coëfficiënt

**Gebruik:**
```bash
python quick_test_2.py
```

**Waarom zwakke correlatie?** Random wachtwoorden matchen niet het echte wachtwoord, dus ze falen op verschillende posities. De lengte alleen is niet genoeg om het timing patroon te zien.

---

### quick_test_3.py - Perfecte Timing Attack Demonstratie ⭐
**Doel:** Bewijs de timing attack vulnerability met wetenschappelijke precisie.

**Wat het doet:**
- Test gebruiker **user20** (wachtwoord: 'thisisaverylongpass456', 22 karakters)
- Test **10 calls** voor elk aantal **correcte startende karakters** (0-22)
- Bouwt wachtwoorden die beginnen met het correcte prefix:
  - 0 correct: 'xxxxxxxxxxxxxxxxxxxxxx' → ~13ms
  - 1 correct: 'txxxxxxxxxxxxxxxxxxxxx' → ~23ms
  - 2 correct: 'thxxxxxxxxxxxxxxxxxxxx' → ~33ms
  - ...
  - 22 correct: 'thisisaverylongpass456' → ~227ms

**Output:**
1. **Resultaten tabel**: Gemiddelde tijd per aantal correcte karakters
2. **Analyse**:
   - Gemiddelde toename: **9.45ms** per correct karakter (zeer dicht bij 10ms!)
   - Detail van eerste 10 incrementen (elk ~10ms)
3. **ASCII visualisatie**: Grafiek toont perfecte lineaire relatie
4. **Statistische analyse**:
   - Correlatie coëfficiënt: **r = 0.9989** (bijna perfecte correlatie!)
   - Status: "ZEER STERKE POSITIEVE CORRELATIE"

**Gebruik:**
```bash
python quick_test_3.py
```

**Conclusie:** Dit bewijst wetenschappelijk dat de timing attack werkt. De bijna perfecte correlatie toont dat een aanvaller betrouwbaar karakters kan raden.

---

### quick_test_4.py - Automatische Password Cracker 🔓
**Doel:** Demonstreer een werkende exploit die alle 20 wachtwoorden automatisch kraakt.

**Hoe het werkt:**

**Stap 1: Lengte Detectie**
```
Voor elke lengte 4-24:
  - Test wachtwoord van alleen 'x' karakters
  - Meet response tijd (met 3 samples)
  - Sorteer op langste tijd
  - Lengte met langste tijd = correct
    (alle karakters worden getest, dus maximale tijd)
```

**Stap 2: Karakter-voor-Karakter Cracking**
```
Voor elke positie in wachtwoord:
  Voor elk mogelijk karakter (a-z, 0-9):
    - Bouw: [gekraakte chars] + [test char] + [padding met 'x']
    - Meet response tijd (met 3 samples)
    - Karakter met langste tijd = correct
  Voeg beste karakter toe aan gekraakt wachtwoord
```

**Stap 3: Verificatie**
- Test volledig gekraakt wachtwoord
- Bij falen: probeer variaties van laatste karakter

**Output per gebruiker:**
```
================================================================================
Cracking password for: user1
================================================================================

Stap 1: Bepaal wachtwoordlengte...
  Top 5 lengtes met langste response tijden:
    1. Lengte 4: 13.77ms ← WAARSCHIJNLIJKE LENGTE
    2. Lengte 23: 4.14ms
    ...
  → Geschatte lengte: 4 karakters

Stap 2: Kraak karakter voor karakter...
  Pos 1/4: 'a' (24.4ms) → 'a'
  Pos 2/4: 'b' (33.9ms) → 'ab'
  Pos 3/4: 'c' (44.2ms) → 'abc'
  Pos 4/4: 'd' → 'abcd' ✓ GEVONDEN!
```

**Eindresultaat:**
- Tabel met alle 20 gebruikers en hun gekraakte wachtwoorden
- Success rate percentage
- Totale tijd

**Gebruik:**
```bash
python quick_test_4.py  # Duurt ~5-10 minuten voor alle 20 users
```

**Efficiency:** In plaats van 36^23 pogingen (brute force) zijn slechts 36 × 23 = 828 pogingen nodig per wachtwoord!

---

### quick_test_5.py - Statistische Robuuste Cracker 📊⭐
**Doel:** Verbeterde versie met statistische analyse voor betrouwbaardere resultaten in ruis-gevoelige omgevingen.

**Belangrijkste Verbeteringen:**

**1. Mediaan i.p.v. Gemiddelde**
```python
# Probleem met gemiddelde: één outlier (50ms) beïnvloedt sterk
times = [10, 11, 10, 50, 11]  # 1 outlier
mean = 18.4ms   # Sterk beïnvloed!
median = 11ms   # Robuust!
```

**2. Outlier Detection met IQR Methode**
```
IQR (Interquartile Range) = Q3 - Q1
Outliers = waarden buiten [Q1 - 1.5×IQR, Q3 + 1.5×IQR]
→ Verwijder outliers voor betrouwbaarder resultaat
```

**3. Confidence Scoring**
- Elk gekraakt karakter krijgt een confidence score (0-100%)
- Gebaseerd op timing verschil tussen beste en tweede beste kandidaat
- Overall confidence voor volledig wachtwoord

**4. Betrouwbaarheidsanalyse**
```
Standaard deviatie < 1.0ms = "hoog" betrouwbaar
Standaard deviatie < 2.0ms = "gemiddeld" betrouwbaar
Standaard deviatie > 2.0ms = "laag" betrouwbaar
```

**5. Meer Samples met Filtering**
- 7 samples per meting (i.p.v. 3)
- Outliers worden automatisch gedetecteerd en verwijderd
- Aantal verwijderde outliers wordt gerapporteerd

**Output voorbeeld:**
```
Stap 1: Detecteer wachtwoordlengte met statistische analyse
  Testing lengtes 4-25 met 5 samples elk...

  Top 5 kandidaten (gesorteerd op mediaan response tijd):
    1. Lengte  4: mediaan= 13.85ms, stdev= 0.22ms (betrouwbaarheid: hoog) ← BESTE
    2. Lengte 18: mediaan=  3.48ms, stdev= 0.24ms (betrouwbaarheid: hoog)
    ...
  
  → Gedetecteerde lengte: 4 karakters
  → Confidence score: 100.0%
  → Timing verschil met #2: 10.37ms

Stap 2: Kraak 4 karakters met statistische analyse...
  Pos 1/4: 'a' (conf:  97.8%) → 'a'
       Top 3: 'a':23.8ms, 's':14.0ms, '0':13.9ms
  Pos 2/4: 'b' (conf:  95.4%) → 'ab'
       Top 3: 'b':33.7ms, 't':24.1ms, 'x':24.1ms
```

**Eindresultaat:**
```
Username     Wachtwoord                Confidence   Status
------------------------------------------------------------------------
user1        abcd                      98.9%        ✓ CORRECT
user2        test5                     96.5%        ✓ CORRECT
...

High confidence (≥70%): 18/20
```

**Gebruik:**
```bash
python quick_test_5.py  # Duurt ~10-15 minuten (meer samples)
```

**Wanneer te gebruiken:**
- **quick_test_4.py**: Snelle resultaten op stabiel netwerk (localhost)
- **quick_test_5.py**: Betrouwbare resultaten met veel netwerk ruis, of voor wetenschappelijk onderzoek

**Statistische methoden:**
- ✓ Mediaan voor centrale tendens
- ✓ IQR voor outlier detectie  
- ✓ Standaard deviatie voor betrouwbaarheid
- ✓ Confidence scoring voor validatie
- ✓ Multiple samples met filtering

---

## Vergelijking Test Scripts

| Script | Calls | Doel | Timing Pattern | Resultaat |
|--------|-------|------|----------------|-----------|
| `test_server.py` | 100 | Server validatie | Gemengd | Pass/Fail test |
| `quick_test.py` | ~15 | Quick demo | ✓ Zichtbaar | Educatief |
| `quick_test_2.py` | 300 | Lengte analyse | ✗ Zwak | r = -0.32 |
| `quick_test_3.py` | 240 | Bewijs concept | ✓✓ Perfect | r = 0.9989 |
| `quick_test_4.py` | ~1,656/user | Praktische exploit | ✓ Effectief | ~100% success |
| `quick_test_5.py` | ~2,520/user | Robuuste exploit | ✓✓ Zeer effectief | >95% success |

**Aanbevolen volgorde:**
1. `quick_test.py` - Begrijp het concept
2. `quick_test_3.py` - Zie het bewijs
3. `quick_test_4.py` - Zie de exploit in actie
4. `quick_test_5.py` - Zie professionele implementatie

---

## 💡 Usage Examples

### Example 1: Basis Connectivity Test
```bash
$ python quick_test.py
============================================================
Quick Server Test
============================================================

Test 1: Correcte login (user1, abcd)
Result: Password correct. Access Granted.
Time: 43.65ms

Test 4: Timing Attack Demonstratie
✗ Password 'x123' (0 correct chars):  13.78ms
✗ Password 'a123' (1 correct chars):  24.32ms  ← +10ms
✗ Password 'ab12' (2 correct chars):  34.53ms  ← +10ms
✗ Password 'abc1' (3 correct chars):  44.48ms  ← +10ms
✓ Password 'abcd' (4 correct chars):  45.21ms  ← +10ms
```

### Example 2: Wetenschappelijk Bewijs
```bash
$ python quick_test_3.py
Correlatie coëfficiënt (r): 0.9989
✓ ZEER STERKE POSITIEVE CORRELATIE
  → Elk correct karakter resulteert in ~10ms langere response tijd
  → Timing attack vulnerability is DUIDELIJK aanwezig!
```

### Example 3: Automatische Password Cracking
```bash
$ python quick_test_4.py
================================================================================
Cracking password for: user1
================================================================================

Stap 1: Bepaal wachtwoordlengte...
  → Geschatte lengte: 4 karakters

Stap 2: Kraak karakter voor karakter...
  Pos 1/4: 'a' (24.4ms) → 'a'
  Pos 2/4: 'b' (33.9ms) → 'ab'
  Pos 3/4: 'c' (44.2ms) → 'abc'
  Pos 4/4: 'd' → 'abcd' ✓ GEVONDEN!
```

---

## 📊 Results

### Timing Pattern Analysis

De `quick_test_3.py` demonstreert de perfecte lineaire relatie tussen correcte karakters en response tijd:

```
Correct karakters | Response tijd | Toename
------------------|---------------|--------
0                 | 13.46ms       | -
1                 | 23.53ms       | +10.07ms
2                 | 33.77ms       | +10.24ms
3                 | 43.85ms       | +10.09ms
...               | ...           | ~10ms
22                | 221.25ms      | +10.10ms (gem)
```

**Correlatie: r = 0.9989** (bijna perfect!)

### Attack Efficiency

| Wachtwoord Lengte | Brute Force Pogingen | Timing Attack Pogingen | Tijdsbesparing |
|-------------------|----------------------|------------------------|----------------|
| 4 karakters       | 1.7 miljoen          | 144                    | 99.99%         |
| 8 karakters       | 2.8 biljoen          | 288                    | 99.99999%      |
| 23 karakters      | 1.7×10³⁵             | 828                    | ~100%          |

---

## 🤝 Contributing

Dit is een educatief project. Contributions zijn welkom voor:
- Verbeteringen aan documentatie
- Nieuwe test scenario's
- Performance optimalisaties
- Bug fixes

**Pull requests zijn welkom!**

---

## ⚠️ Disclaimer

**BELANGRIJK:** Dit project is uitsluitend bedoeld voor educatieve doeleinden.

- ❌ Gebruik deze code NIET voor illegale activiteiten
- ❌ Voer NOOIT timing attacks uit op systemen zonder toestemming
- ✅ Gebruik alleen voor leren en onderzoek
- ✅ Test alleen op je eigen systemen

Het uitvoeren van unauthorized timing attacks is illegaal en kan strafrechtelijke vervolging opleveren.

**Dit project dient om:**
- Developers bewust te maken van timing vulnerabilities
- Studenten te leren over side-channel attacks
- Best practices voor secure password verification te demonstreren

---

## 📄 License

Dit project is gelicenseerd onder de MIT License - zie het [LICENSE](LICENSE) bestand voor details.

---

## 🙏 Acknowledgments

- Hanze University of Applied Sciences - Network Security Course
- WebSocket protocol voor real-time communicatie
- Python asyncio en websockets libraries

---

## 📚 Further Reading

**Timing Attacks:**
- [Remote Timing Attacks are Practical (Paper)](https://crypto.stanford.edu/~dabo/papers/webtiming.pdf)
- [Wikipedia: Timing Attack](https://en.wikipedia.org/wiki/Timing_attack)
- [OWASP: Testing for Timing Attacks](https://owasp.org/www-community/attacks/Timing_attack)

**Constant-Time Programming:**
- [Python secrets module](https://docs.python.org/3/library/secrets.html)
- [hmac.compare_digest()](https://docs.python.org/3/library/hmac.html#hmac.compare_digest)

**Side-Channel Attacks:**
- [Spectre & Meltdown](https://spectreattack.com/)
- [Cache Timing Attacks on AES](https://cr.yp.to/antiforgery/cachetiming-20050414.pdf)

---

<div align="center">

**⭐ Star this repo if you find it useful!**

Made with ❤️ for educational purposes

[Report Bug](../../issues) · [Request Feature](../../issues)

</div>

## Security Implicaties

Deze vulnerability laat zien waarom:
1. Wachtwoord verificatie altijd **constant-time** moet zijn
2. Timing side-channels serieuze security risico's zijn
3. Zelfs kleine timing verschillen geëxploiteerd kunnen worden

### Real-World Impact
- **Efficiency van attack**: 36 × lengte pogingen vs 36^lengte pogingen
  - Voor 8-karakter wachtwoord: 288 vs 2,821,109,907,456 pogingen
  - Voor 23-karakter wachtwoord: 828 vs 1.7×10^35 pogingen
- **Detectie**: Moeilijk te detecteren (normale login pogingen)
- **Preventie**: Vereist bewuste implementatie van constant-time algoritmes

### Kwetsbare Code
```python
# KWETSBAAR - character-by-character comparison
def check_password(actual, provided):
    if len(provided) == len(actual):
        for i in range(len(provided)):
            if provided[i] != actual[i]:
                return False  # Early return = timing leak!
        return True
    return False
```

### Veilige Code
```python
# VEILIG - constant-time comparison
import hmac

def check_password(actual, provided):
    # hmac.compare_digest gebruikt constant-time vergelijking
    return hmac.compare_digest(actual, provided)
```

### Andere Toepassingen
Timing attacks zijn niet beperkt tot wachtwoorden:
- **Cryptografische keys**: RSA, AES key extraction
- **CSRF tokens**: Token validatie timing
- **Database queries**: SQL injection timing
- **Cache timing**: Spectre/Meltdown exploits

## Beveiliging

Om deze vulnerability te voorkomen:
```python
import hmac

def secure_check_password(actual_password, provided_password):
    # Constant-time comparison
    return hmac.compare_digest(actual_password, provided_password)
```
