#!/bin/bash

# Script om de server te starten in WSL

echo "Starting Timing Attack Demo Server..."
echo "=========================================="
echo ""

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "⚠️  Virtual environment not found!"
    echo "Creating venv..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Installing dependencies..."
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

echo "✓ Virtual environment activated"
echo ""
echo "Starting server on ws://127.0.0.1:8080"
echo "Press Ctrl+C to stop the server"
echo "=========================================="
echo ""

python server.py
