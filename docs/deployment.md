# Deployment

## A. Cluster lokal dengan kind (disarankan untuk tugas ini)

Tidak memerlukan akun cloud. Image dimuat langsung ke cluster, tidak perlu push ke registry.

1. Pasang kind dan kubectl (lihat dokumentasi resmi masing-masing).
2. Buat cluster: `kind create cluster --name burnout`
3. Latih model dan build image: `make -C mlops train && make -C mlops build`
4. Muat image ke cluster: `make -C mlops kind-load`
5. Pasang metrics-server untuk HPA:
   ```bash
   kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
   kubectl patch deployment metrics-server -n kube-system --type=json \
     -p='[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'
   ```
6. Deploy: `make -C mlops deploy`, lalu `make -C mlops status`
7. Hapus cluster setelah selesai: `kind delete cluster --name burnout`

## B. GKE (opsional)

1. Buat cluster Autopilot, lalu `gcloud container clusters get-credentials`.
2. Push image ke registry, misalnya `make -C mlops push REGISTRY=ghcr.io/USERNAME/`. Jadikan paket publik agar GKE bisa menariknya.
3. Ganti nama image di `k8s/*.yaml` menjadi `ghcr.io/USERNAME/burnout-*:latest`, dan ubah `imagePullPolicy` menjadi `Always`.
4. Deploy dengan `make -C mlops deploy`.

## Demo yang diminta naskah

- Status cluster: `kubectl get deploy,svc,cm,hpa,pods`
- Self-healing: `kubectl delete pod -l app=backend --wait=false`, lalu `kubectl get pods -l app=backend -w`
- HPA: jalankan `kubectl get hpa backend-hpa -w` dan `k6 run experiments/loadtest.js` lewat `kubectl port-forward svc/backend 8000:8000`
