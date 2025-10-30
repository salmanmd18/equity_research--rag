.PHONY: run-api run-ui test lint docker-build

run-api:
	uvicorn app.main:app --reload --port 8000

run-ui:
	streamlit run ui/streamlit_app.py

test:
	pytest -q

lint:
	black . && isort .

docker-build:
	docker build -t equity-rag .
