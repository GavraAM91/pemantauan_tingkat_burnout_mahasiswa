REGISTRY ?= ghcr.io/USERNAME
TAG ?= latest
MLFLOW_URI ?= http://localhost:5000

train:
	cd ../model && MLFLOW_URI=$(MLFLOW_URI) python train.py && python evaluate.py

build:
	docker build -f ../docker/Dockerfile.model -t $(REGISTRY)/burnout-model:$(TAG) ..
	docker build -f ../docker/Dockerfile.backend -t $(REGISTRY)/burnout-backend:$(TAG) ..
	docker build -f ../docker/Dockerfile.frontend -t $(REGISTRY)/burnout-frontend:$(TAG) ..

push:
	docker push $(REGISTRY)/burnout-model:$(TAG)
	docker push $(REGISTRY)/burnout-backend:$(TAG)
	docker push $(REGISTRY)/burnout-frontend:$(TAG)

deploy:
	kubectl apply -f ../k8s/

status:
	kubectl get pods,svc,hpa
