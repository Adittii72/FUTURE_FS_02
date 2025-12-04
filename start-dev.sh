#!/bin/bash

# Bash script to start both backend and frontend

echo "Starting ZeeFash Development Servers..."

# Start Backend
echo "Starting Django Backend..."
cd backend/backend
python manage.py runserver &
BACKEND_PID=$!

# Wait a bit for backend to start
sleep 3

# Start Frontend
echo "Starting React Frontend..."
cd ../../frontend
npm run dev &
FRONTEND_PID=$!

echo ""
echo "✅ Both servers are running!"
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:5173"
echo "API Docs: http://localhost:8000/api/docs/"
echo ""
echo "Press Ctrl+C to stop both servers"

# Wait for Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
wait
