# 🧁 Can Kubernetes reach my Flask app?

**A pod can be running and still be unreachable.** This lab follows a request from a Service to one small Flask app. It checks where the request could get lost.

[![Flask and container checks](https://github.com/rubak714/Flask_App_Kubernetes/actions/workflows/check.yml/badge.svg)](https://github.com/rubak714/Flask_App_Kubernetes/actions/workflows/check.yml)

## 🌍 The real problem, and who it helps

A developer changes the name of a port. The app still starts. The Service still points to the old name. How could a junior engineer catch that before a deployment?

## 🧒 How I would explain it to a 10-year-old

In my original bakery story, Jenny packages a cake and Kube looks after it. Now imagine a customer waiting at the counter. The sign sends the order to a particular kitchen window. If someone renames that window and forgets to change the sign, the cake is ready but the customer gets nothing.

## 🧩 How it works

```mermaid
flowchart LR
  Browser -->|localhost 8080| Forward[kubectl port-forward]
  Forward -->|Service port 80| Service[flask-service]
  Service -->|targetPort http| Pod[Pod with app label flask-app]
  Pod -->|5000| Flask
  Kubelet -->|GET /healthz| Flask
```

The diagram follows how the forwarding target is selected. Port forwarding connects directly to a selected pod. It leaves in-cluster Service networking untested.

| Tool | What to look at |
|---|---|
| [Flask](app/app.py) | The homepage and a small JSON health response. |
| [Docker](Dockerfile) | Gunicorn runs as user 10001 on port 5000. |
| [Deployment](k8s/deployment.yaml) | One pod, resource limits and HTTP probes. |
| [Service](k8s/service.yaml) | Selects matching labels and maps port 80 to the port named `http`. |
| [Jenkins](Jenkinsfile) and [GitHub Actions](.github/workflows/check.yml) | Both run the same offline tests, image build and [smoke check](ci/smoke.sh). |

## 🚀 Try it yourself

From the repository root in a Linux shell with Python 3.12:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m unittest -v
docker build -t flask-cicd-app:lab .
sh ci/smoke.sh flask-cicd-app:lab
```

The smoke check starts its own container on a spare loopback port and stops only that container. Jenkins needs a trusted Linux agent with Python, venv, Docker, curl and Git. Choose a Pipeline from SCM with the root Jenkinsfile. Keep cluster credentials off the agent. Deployment is a [separate Minikube exercise](Installation/README.md).

## 📊 Results

[Four tests](test_lab.py) check the homepage, JSON response, labels, and port and probe wiring. GitHub Actions also checks the built image. Neither check proves a live Kubernetes rollout or Jenkins run. See [the original screenshots and the new evidence checklist](Results/README.md).

## 🌱 What I learned, and my proof

The previous pipeline counted running pods and rolled back unless there was exactly one. During a rolling update two pods can briefly coexist. The manual exercise uses rollout status and a real request instead.

**My exercise is open.** In a local copy, change the Service target from `http` to `wrong`. Run the tests again. Explain which assertion caught the problem, restore `http`, then capture the passing check. No cluster required.

## 🚧 What is left

Both probes use the same path because the app has no external dependencies. If a database is added, decide which failures should remove a pod from traffic and which should trigger a restart. See [Kubernetes probe semantics](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/).


## 🙋 Who did what

<table>
<tr><th width="220" align="left">Who</th><th width="620" align="left">Contribution</th></tr>
<tr><td>Rubaiya Kabir Pranti</td><td>Human project lead. Chose the learning goal and the scope, owns the decisions and analysis, and will add her own run evidence.</td></tr>
<tr><td>Claude</td><td>AI assistant on earlier portfolio work and the reference writing style. No specific code in this update is attributed to Claude.</td></tr>
<tr><td>OpenAI Codex</td><td>AI assistant for the technical changes, tests, documentation and automated checks in this revision.</td></tr>
</table>
