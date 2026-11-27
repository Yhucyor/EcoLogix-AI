#!/bin/bash
# Replace environment variables in index.html after build

if [ -z "$VITE_API_URL" ]; then
  echo "Warning: VITE_API_URL not set, using empty string"
  VITE_API_URL=""
fi

# Replace placeholder in built index.html
if [ -f "dist/index.html" ]; then
  sed -i "s|%VITE_API_URL%|${VITE_API_URL}|g" dist/index.html
  echo "✅ Replaced VITE_API_URL in dist/index.html"
else
  echo "⚠️ dist/index.html not found, skipping replacement"
fi
