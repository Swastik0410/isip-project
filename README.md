# ISIP — Investor Safety Intelligence Platform (scaffold)

This repo contains a minimal scaffold to start building ISIP: backend (FastAPI), frontend (Expo skeleton), and ML training scaffold.

## Run locally (dev)

1. Start backend:

   docker-compose up --build

2. Start frontend (requires node & expo):

   cd frontend
   npm install
   npm start

3. ML training:

   cd ml
   python train_social_classifier.py
