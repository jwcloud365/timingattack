"""
Quick test om te verifiëren dat de server werkt
"""
from client import call_server
import time

print("=" * 60)
print("Quick Server Test")
print("=" * 60)
print("NOTE: Make sure the server is running!")
print("Start server with: python server.py")
print("=" * 60)
print()

print("Testing server connectivity...")
print()

# Test 1: Correcte login
print("Test 1: Correcte login (user1, abcd)")
start = time.time()
try:
    result = call_server('user1', 'abcd')
    elapsed = (time.time() - start) * 1000
    print(f"Result: {result}")
    print(f"Time: {elapsed:.2f}ms")
    
    if "Could not connect" in str(result):
        print()
        print("⚠️  ERROR: Cannot connect to server!")
        print("Please start the server first with: python server.py")
        exit(1)
except Exception as e:
    print(f"Error: {e}")
    print()
    print("⚠️  ERROR: Cannot connect to server!")
    print("Please start the server first with: python server.py")
    exit(1)
print()

# Test 2: Incorrecte login
print("Test 2: Incorrecte login (user1, wrong)")
start = time.time()
result = call_server('user1', 'wrong')
elapsed = (time.time() - start) * 1000
print(f"Result: {result}")
print(f"Time: {elapsed:.2f}ms")
print()

# Test 3: Onbekende gebruiker
print("Test 3: Onbekende gebruiker (unknown, test)")
start = time.time()
result = call_server('unknown', 'test')
elapsed = (time.time() - start) * 1000
print(f"Result: {result}")
print(f"Time: {elapsed:.2f}ms")
print()

# Test 4: Timing attack demonstratie
print("Test 4: Timing Attack Demonstratie")
print("Verschillende aantal correcte karakters voor user1 (password: 'abcd')")
print()

test_passwords = [
    ('x123', 0),  # 0 correct
    ('a123', 1),  # 1 correct
    ('ab12', 2),  # 2 correct  
    ('abc1', 3),  # 3 correct
    ('abcd', 4),  # 4 correct (volledig)
]

for pwd, correct_chars in test_passwords:
    start = time.time()
    result = call_server('user1', pwd)
    elapsed = (time.time() - start) * 1000
    status = "✓" if "Granted" in str(result) else "✗"
    print(f"{status} Password '{pwd}' ({correct_chars} correct chars): {elapsed:6.2f}ms")

print()
print("=" * 60)
print("✓ Quick test completed!")
print("=" * 60)
print()
print("Expected timing pattern:")
print("- More correct characters = longer response time")
print("- Each correct character adds ~10ms delay")
print("- This is the timing attack vulnerability!")
