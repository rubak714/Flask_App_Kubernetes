# Run the app on a separate local Minikube profile

Use a personal computer with Docker, [Minikube](https://minikube.sigs.k8s.io/docs/start/) and kubectl. Start in the repository root. Choose a fresh profile reserved for this lab. Do not reuse a shared cluster.

```bash
minikube start -p flask-lab --driver=docker
minikube -p flask-lab image build -t flask-cicd-app:lab .
kubectl --context=flask-lab apply -f k8s/
kubectl --context=flask-lab rollout status deployment/flask-app-deployment --timeout=90s
kubectl --context=flask-lab get pods -l app=flask-app
kubectl --context=flask-lab port-forward service/flask-service 8080:80
```

From another terminal, try `curl http://127.0.0.1:8080/healthz` and visit the homepage. Press Ctrl+C to stop the forwarding session. Pause the dedicated lab with `minikube stop -p flask-lab`.

| Symptom | First check |
|---|---|
| ErrImageNeverPull | Run `minikube -p flask-lab image ls`. The image name and tag must match the manifest. |
| Pod running but unready | Inspect `kubectl --context=flask-lab describe pods -l app=flask-app` for probe events. |
| Port 8080 busy | Forward 8081:80 and change the browser address. |
| Rebuilt code still looks old | Reusing an image tag does not update the pod template. After rebuilding on this lab profile, use `kubectl --context=flask-lab rollout restart deployment/flask-app-deployment` and recheck rollout status. |

See the [proof checklist](../Results/README.md).
