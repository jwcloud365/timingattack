"""
Quick test 3: Timing analyse met correct startende wachtwoorden
Test wachtwoorden die starten met correcte karakters om timing attack te demonstreren
"""
from client import call_server
import time
import string

print("=" * 80)
print("Timing Attack Demonstratie - Correcte Karakters vs Response Tijd")
print("=" * 80)
print("NOTE: Make sure the server is running!")
print("=" * 80)
print()

# We gebruiken user20 met het langste wachtwoord: 'thisisaverylongpass456' (23 chars)
test_user = 'user20'
correct_password = 'thisisaverylongpass456'

print(f"Test gebruiker: {test_user}")
print(f"Correct wachtwoord: '{correct_password}' (lengte: {len(correct_password)})")
print()
print("Testing: 10 calls per aantal correcte karakters (0-23)")
print(f"Totaal: {24 * 10} calls")
print()
print("Starting tests...")
print()

# Dictionary om resultaten per aantal correcte karakters op te slaan
results_by_correct_chars = {}

# Test voor elk aantal correcte karakters
total_calls = 0
for correct_chars in range(0, len(correct_password) + 1):
    times = []
    
    # 10 calls per aantal correcte karakters
    for attempt in range(10):
        # Bouw wachtwoord: eerste N karakters correct, rest verkeerd
        if correct_chars == 0:
            # Volledig verkeerd wachtwoord (zelfde lengte)
            password = 'x' * len(correct_password)
        elif correct_chars == len(correct_password):
            # Volledig correct wachtwoord
            password = correct_password
        else:
            # Eerste N karakters correct, rest verkeerd
            password = correct_password[:correct_chars] + 'x' * (len(correct_password) - correct_chars)
        
        # Meet de tijd
        start = time.time()
        result = call_server(test_user, password)
        elapsed = (time.time() - start) * 1000  # Convert to ms
        
        # Check of server bereikbaar is
        if attempt == 0 and correct_chars == 0:
            if "Could not connect" in str(result):
                print()
                print("⚠️  ERROR: Cannot connect to server!")
                print("Please start the server first with: python server.py")
                exit(1)
        
        times.append(elapsed)
        total_calls += 1
        
        # Progress indicator
        if total_calls % 24 == 0:
            print(f"Progress: {total_calls}/{24*10} calls completed...")
    
    # Bereken statistieken
    avg_time = sum(times) / len(times)
    min_time = min(times)
    max_time = max(times)
    
    results_by_correct_chars[correct_chars] = {
        'avg': avg_time,
        'min': min_time,
        'max': max_time,
        'times': times
    }

print()
print("=" * 80)
print("RESULTATEN: Gemiddelde Response Tijd per Aantal Correcte Karakters")
print("=" * 80)
print()
print(f"{'Correct':<10} {'Gemiddeld (ms)':<18} {'Min (ms)':<12} {'Max (ms)':<12} {'Status':<15}")
print("-" * 80)

for correct_chars in range(0, len(correct_password) + 1):
    stats = results_by_correct_chars[correct_chars]
    avg = stats['avg']
    min_t = stats['min']
    max_t = stats['max']
    
    if correct_chars == len(correct_password):
        status = "✓ VOLLEDIG"
    elif correct_chars == 0:
        status = "✗ GEEN"
    else:
        status = f"~{correct_chars}/{len(correct_password)}"
    
    print(f"{correct_chars:<10} {avg:>15.2f} {min_t:>12.2f} {max_t:>12.2f} {status:<15}")

print("-" * 80)
print()

# Analyse: bereken gemiddelde tijd toename per extra correct karakter
print("=" * 80)
print("ANALYSE: Timing Attack Pattern")
print("=" * 80)
print()

# Bereken de tijd toename tussen opeenvolgende aantal correcte karakters
increments = []
for correct_chars in range(1, len(correct_password) + 1):
    increment = results_by_correct_chars[correct_chars]['avg'] - results_by_correct_chars[correct_chars-1]['avg']
    increments.append(increment)

avg_increment = sum(increments) / len(increments)

print(f"Gemiddelde tijd toename per extra CORRECT karakter: {avg_increment:.2f}ms")
print(f"Verwachte tijd toename (volgens code): 10.00ms per correct karakter")
print()

# Toon eerste 10 incrementen in detail
print("Detail van eerste 10 incrementen:")
for i in range(min(10, len(increments))):
    inc = increments[i]
    print(f"  {i} → {i+1} correcte karakters: +{inc:>6.2f}ms")
print()

# Visualisatie met ASCII grafiek
print("=" * 80)
print("VISUALISATIE: Response Tijd vs Aantal Correcte Karakters")
print("=" * 80)
print()

# Bepaal schaal voor grafiek
max_avg = max(stats['avg'] for stats in results_by_correct_chars.values())
scale = 60 / max_avg  # 60 karakters breed

print(f"{'Correct':<10} {'Tijd (ms)':<12} {'Grafiek (elke # ≈ {max_avg/60:.1f}ms)'}")
print("-" * 80)

for correct_chars in range(0, len(correct_password) + 1):
    avg = results_by_correct_chars[correct_chars]['avg']
    bar_length = int(avg * scale)
    bar = '#' * bar_length
    marker = " ←" if correct_chars == len(correct_password) else ""
    print(f"{correct_chars:<10} {avg:>10.2f}  {bar}{marker}")

print("-" * 80)
print()

# Statistische samenvatting
print("=" * 80)
print("STATISTISCHE SAMENVATTING")
print("=" * 80)
print()

all_times = [t for stats in results_by_correct_chars.values() for t in stats['times']]
overall_avg = sum(all_times) / len(all_times)
overall_min = min(all_times)
overall_max = max(all_times)

print(f"Totaal aantal calls: {total_calls}")
print(f"Overall gemiddelde tijd: {overall_avg:.2f}ms")
print(f"Kortste response tijd: {overall_min:.2f}ms (volledig verkeerd)")
print(f"Langste response tijd: {overall_max:.2f}ms (meeste karakters correct)")
print()

# Correlatie analyse
print("Correlatie tussen aantal correcte karakters en response tijd:")
correct_counts = list(range(0, len(correct_password) + 1))
avgs = [results_by_correct_chars[c]['avg'] for c in correct_counts]

# Bereken simpele lineaire correlatie
mean_correct = sum(correct_counts) / len(correct_counts)
mean_time = sum(avgs) / len(avgs)

numerator = sum((correct_counts[i] - mean_correct) * (avgs[i] - mean_time) for i in range(len(correct_counts)))
denominator_x = sum((c - mean_correct) ** 2 for c in correct_counts) ** 0.5
denominator_y = sum((t - mean_time) ** 2 for t in avgs) ** 0.5
correlation = numerator / (denominator_x * denominator_y)

print(f"Correlatie coëfficiënt (r): {correlation:.4f}")
print()

if correlation > 0.95:
    print("✓ ZEER STERKE POSITIEVE CORRELATIE")
    print("  → Elk correct karakter resulteert in ~10ms langere response tijd")
    print("  → Timing attack vulnerability is DUIDELIJK aanwezig!")
    print("  → Een aanvaller kan karakter voor karakter het wachtwoord kraken!")
elif correlation > 0.9:
    print("✓ STERKE POSITIEVE CORRELATIE")
    print("  → Meer correcte karakters resulteren duidelijk in langere response tijden")
    print("  → Dit bewijst de timing attack vulnerability!")
elif correlation > 0.7:
    print("✓ MATIGE POSITIEVE CORRELATIE")
    print("  → Er is een zichtbaar verband tussen correcte karakters en response tijd")
else:
    print("⚠ ZWAKKE CORRELATIE")
    print("  → Het verband is minder duidelijk (mogelijk door netwerk variance)")

print()
print("=" * 80)
print("✓ Test completed!")
print("=" * 80)
print()
print("EXPLOIT STRATEGIE:")
print("1. Probeer alle mogelijke eerste karakters (a-z, 0-9)")
print("2. Het karakter met de LANGSTE response tijd is correct")
print("3. Herhaal voor het tweede karakter, derde, etc.")
print(f"4. Voor dit wachtwoord ({len(correct_password)} chars): maximaal {36 * len(correct_password)} = {36 * len(correct_password)} pogingen")
print(f"5. Zonder timing attack: {36 ** len(correct_password):.2e} pogingen nodig (brute force)")
