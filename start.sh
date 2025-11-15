#!/bin/bash

# AI Excel Analyzer - Quick Start Script

echo "==================================="
echo "AI Excel Analyzer - Quick Start"
echo "==================================="
echo ""

# Check if backend .env exists
if [ ! -f "backend/.env" ]; then
    echo "⚠️  Warning: backend/.env not found!"
    echo "Creating .env from .env.example..."
    cp backend/.env.example backend/.env
    echo "✅ Created backend/.env"
    echo "⚠️  Please edit backend/.env and add your OpenAI API key before proceeding!"
    echo ""
    exit 1
fi

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check for Python
if ! command_exists python3 && ! command_exists python; then
    echo "❌ Python is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check for Node.js
if ! command_exists node; then
    echo "❌ Node.js is not installed. Please install Node.js 16 or higher."
    exit 1
fi

echo "Starting Backend Server..."
echo "========================="

# Start backend
cd backend

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv 2>/dev/null || python -m venv venv
fi

# Activate venv and install dependencies
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null

# Check if dependencies are installed
if [ ! -f "venv/bin/uvicorn" ] && [ ! -f "venv/Scripts/uvicorn.exe" ]; then
    echo "Installing Python dependencies..."
    pip install -r requirements.txt
fi

# Start backend in background
echo "Starting FastAPI server on http://localhost:8000"
uvicorn main:app --reload &
BACKEND_PID=$!

cd ..

echo ""
echo "Starting Frontend Server..."
echo "==========================="

# Start frontend
cd frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install
fi

# Start frontend
echo "Starting Vite dev server on http://localhost:5173"
npm run dev &
FRONTEND_PID=$!

cd ..

echo ""
echo "✅ Application Started!"
echo "======================="
echo ""
echo "Backend:  http://localhost:8000"
echo "Frontend: http://localhost:5173"
echo ""
echo "Press Ctrl+C to stop all servers"
echo ""

# Wait for Ctrl+C
trap "echo ''; echo 'Stopping servers...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit 0" INT

# Wait for processes
wait
