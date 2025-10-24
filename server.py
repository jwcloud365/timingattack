import asyncio
import websockets
from json import dumps, loads
import time
import random

# Database met 20 username/password combinaties met verschillende lengtes (4-23)
USER_DATABASE = {
    'user1': 'abcd',           # lengte 4
    'user2': 'test5',          # lengte 5
    'user3': 'pass67',         # lengte 6
    'user4': 'secure7',        # lengte 7
    'user5': 'password',       # lengte 8
    'user6': 'mysecret9',      # lengte 9
    'user7': 'testing123',     # lengte 10
    'user8': 'verysecure',     # lengte 10
    'user9': 'hello12345',     # lengte 11
    'user10': 'password1234',  # lengte 12
    'user11': 'secure123456',  # lengte 13
    'user12': 'testing987654',  # lengte 14
    'user13': 'supersecret123',  # lengte 15
    'user14': 'mypassword12345',  # lengte 16
    'user15': 'verylongpass9876',  # lengte 17
    'user16': 'extremelysecure12',  # lengte 18
    'user17': 'testingpassword123',  # lengte 19
    'user18': 'superlongpassword99',  # lengte 20
    'user19': 'veryverysecurepass12',  # lengte 21
    'user20': 'thisisaverylongpass456'  # lengte 23
}

def check_password(actual_password, provided_password):
    """
    Check password character by character with timing vulnerability.
    Delays 10ms for each character checked.
    
    Parameters
    ----------
        actual_password -- the correct password from database
        provided_password -- the password attempt from user
        
    Returns
    -------
        result message string
    """
    if len(provided_password) == len(actual_password):
        for i in range(len(provided_password)):
            # Timing vulnerability: 10ms delay per character check
            time.sleep(0.010)  # 10 milliseconds
            if provided_password[i] != actual_password[i]:
                return "Incorrect password. Access Denied."
        return "Password correct. Access Granted."
    else:
        return "Incorrect password. Access Denied."

async def handle_client(websocket):
    """
    Handle incoming WebSocket connections and login attempts.
    
    Parameters
    ----------
        websocket -- the WebSocket connection object
    """
    try:
        # Receive login attempt
        message = await websocket.recv()
        
        try:
            data = loads(message)
            
            # Expected format: [username, password, variance]
            if not isinstance(data, list) or len(data) < 2:
                await websocket.send(dumps("Invalid request format"))
                return
            
            username = data[0]
            password = data[1]
            variance = data[2] if len(data) > 2 else 0.0
            
            # Add random network delay if variance is specified
            if variance > 0:
                delay = random.uniform(0, variance)
                await asyncio.sleep(delay)
            
            # Check if user exists
            if username not in USER_DATABASE:
                response = "Unknown username. Access Denied."
            else:
                # Check password with timing vulnerability
                actual_password = USER_DATABASE[username]
                response = check_password(actual_password, password)
            
            # Send response back to client
            await websocket.send(dumps(response))
            
        except (ValueError, KeyError) as e:
            await websocket.send(dumps(f"Error processing request: {str(e)}"))
    
    except websockets.exceptions.ConnectionClosed:
        print("Client connection closed unexpectedly")
    except Exception as e:
        print(f"Error handling client: {str(e)}")

async def main():
    """
    Start the WebSocket server on localhost:8080
    """
    print("Starting WebSocket server on ws://127.0.0.1:8080")
    print(f"Loaded {len(USER_DATABASE)} user accounts")
    
    async with websockets.serve(handle_client, "127.0.0.1", 8080):
        print("Server is running. Press Ctrl+C to stop.")
        await asyncio.Future()  # Run forever

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nServer stopped by user")
