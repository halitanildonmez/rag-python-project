# 1. Start Ollama
docker compose up -d

# 2. Pull the models you need
docker exec ollama ollama pull llama3.2
docker exec ollama ollama pull nomic-embed-text

# 3. Install Python deps
pip install -r requirements.txt