#!/bin/sh

# If we are using MySQL, wait for it to be ready
if [ "$DATABASE_URL" ]; then
  # Parse host and port from DATABASE_URL if it is mysql
  # e.g., mysql+pymysql://root:password@db:3306/shopsphere
  host=$(echo $DATABASE_URL | grep -o '@[^:]*' | sed 's/@//')
  port=$(echo $DATABASE_URL | grep -o ':[0-9]*/' | sed 's/://' | sed 's/\///')
  
  if [ -z "$port" ]; then
    port=3306
  fi

  if [ "$host" ]; then
    echo "Waiting for database at $host:$port..."
    while ! nc -z $host $port; do
      sleep 1
    done
    echo "Database is ready!"
  fi
fi

# Run the app
if [ "$ENV" = "prod" ]; then
  echo "Starting production server with Gunicorn (UvicornWorker)..."
  exec gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
else
  echo "Starting development server with Uvicorn..."
  exec uvicorn main:app --host 0.0.0.0 --port 8000 --reload
fi

