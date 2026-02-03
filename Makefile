IMAGE_NAME=taiwan-mcp-hub
PORT=8000

.PHONY: build run dev dev-http sync

sync:
	git submodule update --init --recursive --remote

build:
	docker build --no-cache -t $(IMAGE_NAME) .

run:
	docker run -p $(PORT):$(PORT) --env-file .env $(IMAGE_NAME)

dev:
	python src/server.py --mode stdio

dev-http:
	python src/server.py --mode http --port $(PORT)
