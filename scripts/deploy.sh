#!/usr/bin/env bash
set -e

echo "Baixando a imagem mais recente..."
docker compose pull

echo "Subindo a aplicacao..."
docker compose up -d

echo "Esperando a aplicacao ficar de pe..."
for i in 1 2 3 4 5 6 7 8 9 10; do
  if curl --fail --silent http://localhost:8000/health > /dev/null; then
    echo "Deploy concluido com sucesso!"
    exit 0
  fi
  sleep 3
done

echo "A aplicacao nao respondeu a tempo."
docker compose logs
exit 1