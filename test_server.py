"""
Test script for the WebSocket server.
Tests 100 username/password combinations, of which 5 are correct.
"""

from client import call_server
import time

# 5 correcte combinaties uit de server database
correct_combinations = [
    ('user1', 'abcd'),
    ('user5', 'password'),
    ('user10', 'password1234'),
    ('user15', 'verylongpass9876'),
    ('user20', 'thisisaverylongpass456')
]

# 95 incorrecte combinaties
incorrect_combinations = [
    # Wrong passwords for existing users
    ('user1', 'wrong'),
    ('user2', 'wrong'),
    ('user3', 'incorrect'),
    ('user4', 'fail'),
    ('user5', 'wrongpass'),
    ('user6', 'notright'),
    ('user7', 'badpass'),
    ('user8', 'wrongone'),
    ('user9', 'incorrect1'),
    ('user10', 'badpassword'),
    ('user11', 'wrong12345'),
    ('user12', 'incorrect99'),
    ('user13', 'badpass123'),
    ('user14', 'wrongpassword'),
    ('user15', 'notcorrect999'),
    ('user16', 'failedattempt1'),
    ('user17', 'incorrectpassword'),
    ('user18', 'wronglongpassword'),
    ('user19', 'badverylongpass12'),
    ('user20', 'nottherightoneatall'),
    # More wrong attempts for various users
    ('user1', 'xyz'),
    ('user2', 'test1'),
    ('user3', 'abc123'),
    ('user4', 'qwerty'),
    ('user5', 'pass123'),
    ('user6', '123456789'),
    ('user7', 'letmein'),
    ('user8', 'admin'),
    ('user9', 'welcome'),
    ('user10', 'monkey'),
    # Non-existent users
    ('unknown1', 'password'),
    ('unknown2', 'test'),
    ('unknown3', 'admin'),
    ('hacker', 'password123'),
    ('guest', 'guest'),
    ('admin', 'admin'),
    ('root', 'root'),
    ('test', 'test'),
    ('demo', 'demo'),
    ('user99', 'password'),
    # Random attempts
    ('user1', 'a'),
    ('user2', 'b'),
    ('user3', 'c'),
    ('user4', 'd'),
    ('user5', 'e'),
    ('user6', 'f'),
    ('user7', 'g'),
    ('user8', 'h'),
    ('user9', 'i'),
    ('user10', 'j'),
    ('user11', 'k'),
    ('user12', 'l'),
    ('user13', 'm'),
    ('user14', 'n'),
    ('user15', 'o'),
    ('user16', 'p'),
    ('user17', 'q'),
    ('user18', 'r'),
    ('user19', 's'),
    ('user20', 't'),
    # Short wrong attempts
    ('user1', 'ab'),
    ('user2', 'cd'),
    ('user3', 'ef'),
    ('user4', 'gh'),
    ('user5', 'ij'),
    # Close but wrong
    ('user1', 'abce'),
    ('user5', 'passwor'),
    ('user10', 'password123'),
    ('user15', 'verylongpass987'),
    ('user20', 'thisisaverylongpass45'),
    # More random combinations
    ('bob', 'alice'),
    ('alice', 'bob'),
    ('charlie', 'delta'),
    ('delta', 'charlie'),
    ('user100', '12345'),
    ('testuser', 'testpass'),
    ('newuser', 'newpass'),
    ('olduser', 'oldpass'),
    ('temp', 'temporary'),
    ('sample', 'sample'),
    # Additional wrong passwords
    ('user1', 'abcde'),
    ('user2', 'test123'),
    ('user3', 'pass123'),
    ('user4', 'secure123'),
    ('user5', 'password1'),
    ('user6', 'mysecret'),
    ('user7', 'testing'),
    ('user8', 'verysecur'),
    ('user9', 'hello1234'),
    ('user10', 'password12'),
    ('user11', 'secure12345'),
    ('user12', 'testing98765'),
    ('user13', 'supersecret12'),
    ('user14', 'mypassword1234'),
    ('user15', 'verylongpass987'),
]

def run_tests():
    """
    Run 100 login tests: 5 correct, 95 incorrect.
    Track timing and success rates.
    """
    print("=" * 60)
    print("Starting Server Tests")
    print("=" * 60)
    print(f"Total tests: 100")
    print(f"Expected correct: 5")
    print(f"Expected incorrect: 95")
    print("=" * 60)
    print()
    
    all_tests = correct_combinations + incorrect_combinations
    
    success_count = 0
    failure_count = 0
    error_count = 0
    
    print("Running tests...")
    print()
    
    for i, (username, password) in enumerate(all_tests, 1):
        try:
            start_time = time.time()
            response = call_server(username, password)
            end_time = time.time()
            
            elapsed = (end_time - start_time) * 1000  # Convert to milliseconds
            
            # Determine if this was supposed to be correct
            is_correct_attempt = (username, password) in correct_combinations
            
            if "Access Granted" in response:
                success_count += 1
                status = "✓ SUCCESS"
            elif "Access Denied" in response:
                failure_count += 1
                status = "✗ DENIED"
            else:
                error_count += 1
                status = "! ERROR"
            
            # Print result
            expected = "[CORRECT]" if is_correct_attempt else "[WRONG]"
            print(f"Test {i:3d}: {status} | {expected} | "
                  f"User: {username:12s} | Pass: {password:25s} | "
                  f"Time: {elapsed:6.2f}ms")
            
        except Exception as e:
            error_count += 1
            print(f"Test {i:3d}: ! ERROR | Exception: {str(e)}")
    
    # Print summary
    print()
    print("=" * 60)
    print("Test Summary")
    print("=" * 60)
    print(f"Total tests run: {len(all_tests)}")
    print(f"Successful logins: {success_count}")
    print(f"Failed logins: {failure_count}")
    print(f"Errors: {error_count}")
    print("=" * 60)
    
    # Verify expected results
    if success_count == 5:
        print("✓ PASSED: Correct number of successful logins (5)")
    else:
        print(f"✗ FAILED: Expected 5 successful logins, got {success_count}")
    
    if failure_count == 95:
        print("✓ PASSED: Correct number of failed logins (95)")
    else:
        print(f"✗ FAILED: Expected 95 failed logins, got {failure_count}")
    
    print("=" * 60)

if __name__ == "__main__":
    try:
        run_tests()
    except KeyboardInterrupt:
        print("\n\nTests interrupted by user")
