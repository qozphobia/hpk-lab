# Лабораторна робота №8

```bash
docker build -t fastapi-lab:lab7 .
docker tag fastapi-lab:lab7 fastapi-lab:lab8-v2
kind create cluster --name lab8 --wait 180s
kind load docker-image fastapi-lab:lab7 fastapi-lab:lab8-v2 --name lab8
kubectl apply -f k8s/lab8/namespace.yaml
kubectl apply -f k8s/lab8/deployment.yaml -f k8s/lab8/service.yaml
kubectl apply -f k8s/lab8/preview-deployment.yaml -f k8s/lab8/preview-service.yaml
```

Видалення: `kind delete cluster --name lab8`
