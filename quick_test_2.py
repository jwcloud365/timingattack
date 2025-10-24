"""
Quick test 2: Timing analyse per wachtwoordlengte
Test 10 calls voor elke wachtwoordlengte van 1 tot 30 (totaal 300 calls)
Berekent gemiddelde response tijd per lengte
"""
from client import call_server
import time
import random
import string

print("=" * 80)
print("Timing Attack Analyse - Wachtwoordlengte vs Response Tijd")
print("=" * 80)
print("NOTE: Make sure the server is running!")
print("Start server with: python server.py")
print("=" * 80)
print()
print("Testing: 10 calls per wachtwoordlengte (1-30 karakters)")
print("Totaal: 300 calls")
print()
print("Starting tests...")
print()

# Dictionary om resultaten per lengte op te slaan
results_by_length = {}

# Genereer lowercase letters en cijfers voor random wachtwoorden
chars = string.ascii_lowercase + string.digits

# Test voor elke lengte van 1 tot en met 30
total_calls = 0
for length in range(1, 31):
    times = []
    
    # 10 calls per lengte
    for attempt in range(10):
        # Genereer random wachtwoord van de juiste lengte
        password = ''.join(random.choice(chars) for _ in range(length))
        
        # Meet de tijd
        start = time.time()
        result = call_server('user1', password)
        elapsed = (time.time() - start) * 1000  # Convert to ms
        
        # Check of server bereikbaar is
        if attempt == 0 and length == 1:
            if "Could not connect" in str(result):
                print()
                print("⚠️  ERROR: Cannot connect to server!")
                print("Please start the server first with: python server.py")
                exit(1)
        
        times.append(elapsed)
        total_calls += 1
        
        # Progress indicator
        if total_calls % 30 == 0:
            print(f"Progress: {total_calls}/300 calls completed...")
    
    # Bereken statistieken voor deze lengte
    avg_time = sum(times) / len(times)
    min_time = min(times)
    max_time = max(times)
    
    results_by_length[length] = {
        'avg': avg_time,
        'min': min_time,
        'max': max_time,
        'times': times
    }

print()
print("=" * 80)
print("RESULTATEN: Gemiddelde Response Tijd per Wachtwoordlengte")
print("=" * 80)
print()
print(f"{'Lengte':<10} {'Gemiddeld (ms)':<18} {'Min (ms)':<12} {'Max (ms)':<12} {'Verschil':<10}")
print("-" * 80)

for length in range(1, 31):
    stats = results_by_length[length]
    avg = stats['avg']
    min_t = stats['min']
    max_t = stats['max']
    diff = max_t - min_t
    
    print(f"{length:<10} {avg:>15.2f} {min_t:>12.2f} {max_t:>12.2f} {diff:>10.2f}")

print("-" * 80)
print()

# Analyse: bereken gemiddelde tijd toename per extra karakter
print("=" * 80)
print("ANALYSE: Timing Attack Pattern")
print("=" * 80)
print()

# Bereken de tijd toename tussen opeenvolgende lengtes
increments = []
for length in range(2, 31):
    increment = results_by_length[length]['avg'] - results_by_length[length-1]['avg']
    increments.append(increment)

avg_increment = sum(increments) / len(increments)

print(f"Gemiddelde tijd toename per extra karakter: {avg_increment:.2f}ms")
print(f"Verwachte tijd toename (volgens code): 10.00ms per karakter")
print()

# Visualisatie met ASCII grafiek
print("=" * 80)
print("VISUALISATIE: Response Tijd vs Wachtwoordlengte")
print("=" * 80)
print()

# Bepaal schaal voor grafiek
max_avg = max(stats['avg'] for stats in results_by_length.values())
scale = 60 / max_avg  # 60 karakters breed

print(f"{'Lengte':<8} {'Tijd (ms)':<12} {'Grafiek (elke # = ~{max_avg/60:.1f}ms)'}")
print("-" * 80)

for length in range(1, 31):
    avg = results_by_length[length]['avg']
    bar_length = int(avg * scale)
    bar = '#' * bar_length
    print(f"{length:<8} {avg:>10.2f}  {bar}")

print("-" * 80)
print()

# Statistische samenvatting
print("=" * 80)
print("STATISTISCHE SAMENVATTING")
print("=" * 80)
print()

all_times = [t for stats in results_by_length.values() for t in stats['times']]
overall_avg = sum(all_times) / len(all_times)
overall_min = min(all_times)
overall_max = max(all_times)

print(f"Totaal aantal calls: {total_calls}")
print(f"Overall gemiddelde tijd: {overall_avg:.2f}ms")
print(f"Kortste response tijd: {overall_min:.2f}ms")
print(f"Langste response tijd: {overall_max:.2f}ms")
print()

# Correlatie analyse
print("Correlatie tussen wachtwoordlengte en response tijd:")
lengths = list(range(1, 31))
avgs = [results_by_length[l]['avg'] for l in lengths]

# Bereken simpele lineaire correlatie
mean_length = sum(lengths) / len(lengths)
mean_time = sum(avgs) / len(avgs)

numerator = sum((lengths[i] - mean_length) * (avgs[i] - mean_time) for i in range(len(lengths)))
denominator_x = sum((l - mean_length) ** 2 for l in lengths) ** 0.5
denominator_y = sum((t - mean_time) ** 2 for t in avgs) ** 0.5
correlation = numerator / (denominator_x * denominator_y)

print(f"Correlatie coëfficiënt (r): {correlation:.4f}")
print()

if correlation > 0.9:
    print("✓ STERKE POSITIEVE CORRELATIE")
    print("  → Langere wachtwoorden resulteren duidelijk in langere response tijden")
    print("  → Dit bewijst de timing attack vulnerability!")
elif correlation > 0.7:
    print("✓ MATIGE POSITIEVE CORRELATIE")
    print("  → Er is een zichtbaar verband tussen lengte en response tijd")
else:
    print("⚠ ZWAKKE CORRELATIE")
    print("  → Het verband is minder duidelijk (mogelijk door netwerk variance)")

print()
print("=" * 80)
print("✓ Test completed!")
print("=" * 80)
print()
print("CONCLUSIE:")
print("De timing attack vulnerability is aanwezig wanneer:")
print("- Response tijd consistent toeneemt met wachtwoordlengte")
print("- Gemiddelde toename ~10ms per karakter is")
print("- Correlatie coëfficiënt > 0.9")
