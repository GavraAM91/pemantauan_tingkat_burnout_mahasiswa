REGISTRY ?=
TAG ?= latest
MLFLOW_URI ?= file://$(abspath ..)/mlruns
CLUSTER ?= burnout
IMG_MODEL = $(REGISTRY)burnout-model:$(TAG)
IMG_BACKEND = $(REGISTRY)burnout-backend:$(TAG)
IMG_FRONTEND = $(REGISTRY)burnout-frontend:$(TAG)

.PHONY: train build push kind-load deploy status

train:
	cd ../model && MLFLOW_URI=$(MLFLOW_URI) python train.py && python evaluate.py

build:
	docker build -f ../docker/Dockerfile.model -t $(IMG_MODEL) ..
	docker build -f ../docker/Dockerfile.backend -t $(IMG_BACKEND) ..
	docker build -f ../docker/Dockerfile.frontend -t $(IMG_FRONTEND) ..

push:
	docker push $(IMG_MODEL)
	docker push $(IMG_BACKEND)
	docker push $(IMG_FRONTEND)

kind-load:
	kind load docker-image $(IMG_MODEL) $(IMG_BACKEND) $(IMG_FRONTEND) --name $(CLUSTER)

deploy:
	kubectl apply -f ../k8s/

status:
	kubectl get deploy,pods,svc,hpa
