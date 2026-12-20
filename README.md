<div align="center">



\# 🍱 FoodBridge



\### \*Rescue Food. Feed Communities.\*



\*\*An automated food rescue platform connecting food donors with NGOs, deployed through a fully automated CI/CD + GitOps pipeline.\*\*



<br>



!\[Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge\&logo=python\&logoColor=white)

!\[Flask](https://img.shields.io/badge/Flask-Backend-000000?style=for-the-badge\&logo=flask\&logoColor=white)

!\[Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge\&logo=docker\&logoColor=white)

!\[Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestrated-326CE5?style=for-the-badge\&logo=kubernetes\&logoColor=white)

!\[Helm](https://img.shields.io/badge/Helm-Packaged-0F1689?style=for-the-badge\&logo=helm\&logoColor=white)

!\[Argo CD](https://img.shields.io/badge/Argo%20CD-GitOps-EF7B4D?style=for-the-badge\&logo=argo\&logoColor=white)

!\[GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI%2FCD-2088FF?style=for-the-badge\&logo=githubactions\&logoColor=white)

!\[GHCR](https://img.shields.io/badge/GHCR-Image%20Registry-181717?style=for-the-badge\&logo=github\&logoColor=white)



</div>



\---



\## 📖 Table of Contents



\- \[🌍 What is FoodBridge?](#-what-is-foodbridge)

\- \[✨ Key Highlights](#-key-highlights)

\- \[🗺️ How It Works (Big Picture)](#️-how-it-works-big-picture)

\- \[🏗️ Architecture](#️-architecture)

\- \[🧰 Technology Stack](#-technology-stack)

\- \[📂 Repository Structure](#-repository-structure)

\- \[⚙️ CI/CD Pipeline](#️-cicd-pipeline)

\- \[🐙 Argo CD Configuration](#-argo-cd-configuration)

\- \[☸️ Kubernetes Deployment](#️-kubernetes-deployment)

\- \[❤️ Health Check](#️-health-check)

\- \[🚀 Getting Started](#-getting-started)

\- \[✅ Deployment Verification](#-deployment-verification)

\- \[📸 Screenshots](#-screenshots)

\- \[🔮 Future Improvements](#-future-improvements)

\- \[🎓 Learning Outcomes](#-learning-outcomes)

\- \[🔗 Project Links](#-project-links)



\---



\## 🌍 What is FoodBridge?



Every day, restaurants, events, and households throw away good food, while many communities go hungry.



\*\*FoodBridge\*\* closes that gap. It is a simple web platform where:



| 🧑‍🍳 Donors | 🏛️ NGOs |

|---|---|

| Post surplus food they want to donate | Browse all available donations |

| Share what is available and where | Pick up food and distribute it to people in need |



> 💡 \*\*Two goals in one project:\*\*

> 1. 🌱 \*\*Social impact:\*\* reduce food waste and support communities.

> 2. 🛠️ \*\*Engineering:\*\* demonstrate a complete, production-style \*\*DevOps and GitOps workflow\*\*, from `git push` to a running Kubernetes pod, with zero manual deployment steps.



```mermaid

flowchart LR

&#x20;   A\["🧑‍🍳 Donor<br/>has surplus food"] -->|posts donation| B(("🍱<br/>FoodBridge"))

&#x20;   B -->|lists available food| C\["🏛️ NGO<br/>discovers donations"]

&#x20;   C -->|collects \& distributes| D\["🏘️ Community<br/>gets fed"]



&#x20;   style A fill:#FFE8CC,stroke:#F76707,stroke-width:2px,color:#000

&#x20;   style B fill:#D3F9D8,stroke:#2B8A3E,stroke-width:3px,color:#000

&#x20;   style C fill:#D0EBFF,stroke:#1971C2,stroke-width:2px,color:#000

&#x20;   style D fill:#FFF3BF,stroke:#F08C00,stroke-width:2px,color:#000

```



\---



\## ✨ Key Highlights



| | Feature | Description |

|:-:|---|---|

| 🧪 | \*\*Automated Testing\*\* | Every push runs `pytest` through GitHub Actions |

| 🐳 | \*\*Docker Images\*\* | Application packaged into a container image |

| 🏷️ | \*\*Commit-SHA Versioning\*\* | Each image is tagged with its Git commit SHA, so every version is traceable |

| 📦 | \*\*GHCR Publishing\*\* | Images are pushed to GitHub Container Registry |

| ✍️ | \*\*Auto Helm Update\*\* | CI automatically writes the new image tag into `values.yaml` |

| ☸️ | \*\*Kubernetes + Helm\*\* | Packaged, repeatable cluster deployments |

| 🔄 | \*\*GitOps with Argo CD\*\* | Git is the single source of truth for the cluster |

| 🩹 | \*\*Self-Healing\*\* | Argo CD reverts any manual drift automatically |

| 💾 | \*\*Persistent Storage\*\* | Database survives pod restarts via a Kubernetes PVC |

| ❤️ | \*\*Health Monitoring\*\* | `/health` HTTP endpoint for liveness checks |



\---



\## 🗺️ How It Works (Big Picture)



You change code. Everything else happens automatically.



```mermaid

flowchart LR

&#x20;   S1\["👨‍💻<br/><b>1. Push code</b><br/>to GitHub"] --> S2\["🧪<br/><b>2. Test</b><br/>pytest runs"]

&#x20;   S2 --> S3\["🐳<br/><b>3. Build</b><br/>Docker image"]

&#x20;   S3 --> S4\["📦<br/><b>4. Publish</b><br/>to GHCR"]

&#x20;   S4 --> S5\["✍️<br/><b>5. Update</b><br/>Helm image tag"]

&#x20;   S5 --> S6\["🐙<br/><b>6. Argo CD</b><br/>detects change"]

&#x20;   S6 --> S7\["☸️<br/><b>7. Deploy</b><br/>to Kubernetes"]

&#x20;   S7 --> S8\["🎉<br/><b>8. Live!</b><br/>new version running"]



&#x20;   style S1 fill:#E7F5FF,stroke:#1971C2,stroke-width:2px,color:#000

&#x20;   style S2 fill:#E6FCF5,stroke:#0CA678,stroke-width:2px,color:#000

&#x20;   style S3 fill:#D0EBFF,stroke:#1C7ED6,stroke-width:2px,color:#000

&#x20;   style S4 fill:#E5DBFF,stroke:#7048E8,stroke-width:2px,color:#000

&#x20;   style S5 fill:#FFF3BF,stroke:#F08C00,stroke-width:2px,color:#000

&#x20;   style S6 fill:#FFE8CC,stroke:#F76707,stroke-width:2px,color:#000

&#x20;   style S7 fill:#D0EBFF,stroke:#326CE5,stroke-width:2px,color:#000

&#x20;   style S8 fill:#D3F9D8,stroke:#2B8A3E,stroke-width:3px,color:#000

```



\---



\## 🏗️ Architecture



\### 🔁 CI/CD and GitOps Flow



```mermaid

flowchart TD

&#x20;   DEV\["👨‍💻 <b>Developer</b>"] -->|git push| REPO\["🐙 <b>GitHub Repository</b><br/>main branch"]

&#x20;   REPO --> CI\["⚙️ <b>GitHub Actions</b><br/>CI/CD Workflow"]



&#x20;   subgraph PIPELINE \["🚦 CI/CD Pipeline"]

&#x20;       direction TB

&#x20;       CI --> T\["🧪 <b>Job 1: Test</b><br/>Python 3.12 + pytest"]

&#x20;       T -->|tests pass ✅| B\["🐳 <b>Job 2: Build \& Push</b><br/>Docker image"]

&#x20;       B --> G\["📦 <b>GHCR</b><br/>ghcr.io/rahul702399/foodbridge<br/>tags: commit-SHA + latest"]

&#x20;       G --> U\["✍️ <b>Job 3: GitOps Update</b><br/>write SHA into values.yaml"]

&#x20;   end



&#x20;   U -->|commit and push| REPO2\["📁 <b>Git: helm/foodbridge/values.yaml</b><br/>new image tag"]

&#x20;   REPO2 --> ARGO\["🐙 <b>Argo CD</b><br/>watches the repo"]

&#x20;   ARGO -->|automatic sync| K8S



&#x20;   subgraph K8S \["☸️ Kubernetes Cluster · namespace: foodbridge"]

&#x20;       direction TB

&#x20;       DEP\["📦 <b>Deployment</b><br/>foodbridge"] --> POD\["🍱 <b>FoodBridge Pod</b><br/>Flask + Gunicorn :5000"]

&#x20;       SVC\["🌐 <b>Service</b><br/>NodePort 30080"] --> POD

&#x20;       POD --> PVC\[("💾 <b>PVC</b><br/>foodbridge-pvc · 1Gi<br/>/app/instance")]

&#x20;   end



&#x20;   USER\["🌍 <b>Users / NGOs</b>"] -->|http://node-ip:30080| SVC



&#x20;   style DEV fill:#E7F5FF,stroke:#1971C2,stroke-width:2px,color:#000

&#x20;   style REPO fill:#F1F3F5,stroke:#343A40,stroke-width:2px,color:#000

&#x20;   style REPO2 fill:#F1F3F5,stroke:#343A40,stroke-width:2px,color:#000

&#x20;   style CI fill:#D0EBFF,stroke:#2088FF,stroke-width:2px,color:#000

&#x20;   style T fill:#D3F9D8,stroke:#2B8A3E,stroke-width:2px,color:#000

&#x20;   style B fill:#D0EBFF,stroke:#1C7ED6,stroke-width:2px,color:#000

&#x20;   style G fill:#E5DBFF,stroke:#7048E8,stroke-width:2px,color:#000

&#x20;   style U fill:#FFF3BF,stroke:#F08C00,stroke-width:2px,color:#000

&#x20;   style ARGO fill:#FFE8CC,stroke:#EF7B4D,stroke-width:3px,color:#000

&#x20;   style DEP fill:#DBE4FF,stroke:#326CE5,stroke-width:2px,color:#000

&#x20;   style SVC fill:#DBE4FF,stroke:#326CE5,stroke-width:2px,color:#000

&#x20;   style POD fill:#D3F9D8,stroke:#2B8A3E,stroke-width:3px,color:#000

&#x20;   style PVC fill:#FFF3BF,stroke:#F08C00,stroke-width:2px,color:#000

&#x20;   style USER fill:#FFDEEB,stroke:#C2255C,stroke-width:2px,color:#000

```



\### 🔄 What GitOps Means Here



> \*\*Git is the single source of truth.\*\* Nobody runs `kubectl apply` by hand. The cluster always matches what is in the repository.



```mermaid

sequenceDiagram

&#x20;   autonumber

&#x20;   actor Dev as 👨‍💻 Developer

&#x20;   participant GH as 🐙 GitHub

&#x20;   participant CI as ⚙️ GitHub Actions

&#x20;   participant REG as 📦 GHCR

&#x20;   participant Argo as 🔄 Argo CD

&#x20;   participant K8s as ☸️ Kubernetes



&#x20;   Dev->>GH: Push code to main

&#x20;   GH->>CI: Trigger workflow

&#x20;   CI->>CI: 🧪 Run pytest

&#x20;   CI->>REG: 🐳 Push image (tag = commit SHA)

&#x20;   CI->>GH: ✍️ Commit new tag to values.yaml

&#x20;   Argo->>GH: 👀 Detects Git change

&#x20;   Argo->>K8s: 🚀 Sync new version

&#x20;   K8s-->>Argo: ✅ Healthy

&#x20;   Note over Argo,K8s: Self-heal reverts any manual drift

```



\---



\## 🧰 Technology Stack



| Layer | Technology | Purpose |

|:-:|---|---|

| 🐍 | \*\*Python / Flask\*\* | Backend application |

| 🦄 | \*\*Gunicorn\*\* | Production application server |

| 🐳 | \*\*Docker\*\* | Application containerization |

| 🌿 | \*\*Git \& GitHub\*\* | Source code management |

| ⚙️ | \*\*GitHub Actions\*\* | CI/CD automation |

| 📦 | \*\*GHCR\*\* | Docker image registry |

| ☸️ | \*\*Kubernetes\*\* | Container orchestration |

| ⛵ | \*\*Helm\*\* | Kubernetes package management |

| 🐙 | \*\*Argo CD\*\* | GitOps continuous delivery |

| 📝 | \*\*YAML\*\* | Configuration and manifests |

| 💾 | \*\*PersistentVolumeClaim\*\* | Persistent application storage |



\---



\## 📂 Repository Structure



```text

foodbridge-gitops-platform/

│

├── 🐍 app/                          # Flask application

│   ├── \_\_init\_\_.py

│   └── routes.py

│

├── 🧪 tests/                        # Automated tests

│   └── test\_app.py

│

├── ⛵ helm/                         # Helm chart

│   └── foodbridge/

│       ├── Chart.yaml

│       ├── values.yaml              # ← image tag auto-updated by CI

│       └── templates/

│           ├── deployment.yaml

│           └── service.yaml

│

├── 🐙 argocd/                       # Argo CD application manifest

│   └── foodbridge-app.yaml

│

├── ⚙️ .github/workflows/            # CI/CD pipeline

│   └── ci-cd.yml

│

├── 📋 requirements.txt

├── 🐳 Dockerfile

├── ▶️ run.py

└── 📖 README.md

```



\---



\## ⚙️ CI/CD Pipeline



The GitHub Actions workflow runs \*\*three jobs\*\*, one after the other. A failure in any job stops everything after it.



```mermaid

flowchart LR

&#x20;   J1\["🧪 <b>JOB 1</b><br/>Application Testing"] ==> J2\["🐳 <b>JOB 2</b><br/>Docker Build \& Push"] ==> J3\["✍️ <b>JOB 3</b><br/>GitOps Update"]



&#x20;   style J1 fill:#D3F9D8,stroke:#2B8A3E,stroke-width:3px,color:#000

&#x20;   style J2 fill:#D0EBFF,stroke:#1C7ED6,stroke-width:3px,color:#000

&#x20;   style J3 fill:#FFF3BF,stroke:#F08C00,stroke-width:3px,color:#000

```



\### 🧪 Job 1: Application Testing

\- Checks out the source code

\- Sets up \*\*Python 3.12\*\*

\- Installs application dependencies

\- Runs automated tests with \*\*pytest\*\*



\### 🐳 Job 2: Docker Build and Push

\*Runs only after tests pass.\*

\- Builds the Docker image

\- Tags the image with the \*\*Git commit SHA\*\*

\- Pushes the versioned image to \*\*GitHub Container Registry\*\*

\- Also publishes the `latest` tag



```text

ghcr.io/rahul702399/foodbridge

```



\### ✍️ Job 3: Automatic GitOps Update

\*Runs only after the image is published.\*

\- Updates `helm/foodbridge/values.yaml`

\- Writes the new commit SHA as the Helm image tag

\- Commits and pushes the change back to the repository

\- \*\*Argo CD\*\* detects the change and syncs the Kubernetes deployment



\---



\## 🐙 Argo CD Configuration



The Argo CD `Application` tracks this repository and keeps the cluster in sync.



```yaml

apiVersion: argoproj.io/v1alpha1

kind: Application

metadata:

&#x20; name: foodbridge

&#x20; namespace: argocd

spec:

&#x20; project: default

&#x20; source:

&#x20;   repoURL: https://github.com/rahul702399/foodbridge-gitops-platform.git

&#x20;   targetRevision: main

&#x20;   path: helm/foodbridge

&#x20;   helm:

&#x20;     releaseName: foodbridge

&#x20; destination:

&#x20;   server: https://kubernetes.default.svc

&#x20;   namespace: foodbridge

```



\### 🎛️ GitOps Features



| Feature | Status | Meaning |

|---|:-:|---|

| 🔄 \*\*Automated Sync\*\* | ✅ Enabled | Git changes are applied to the cluster automatically |

| 🩹 \*\*Self-Healing\*\* | ✅ Enabled | Manual changes in the cluster are reverted to match Git |

| 🧹 \*\*Auto-Pruning\*\* | ⛔ Disabled | Protects resources not managed by the chart (such as the PVC) |



\---



\## ☸️ Kubernetes Deployment



The application runs in the \*\*`foodbridge`\*\* namespace.



```mermaid

flowchart LR

&#x20;   U\["🌍 User"] -->|":30080"| SVC\["🌐 Service<br/><b>foodbridge-service</b><br/>NodePort · port 80"]

&#x20;   SVC -->|":5000"| POD\["🍱 Pod<br/><b>foodbridge</b><br/>Flask + Gunicorn"]

&#x20;   POD -->|"mounted at /app/instance"| PVC\[("💾 PVC<br/><b>foodbridge-pvc</b><br/>1 GiB · ReadWriteOnce")]



&#x20;   style U fill:#FFDEEB,stroke:#C2255C,stroke-width:2px,color:#000

&#x20;   style SVC fill:#DBE4FF,stroke:#326CE5,stroke-width:2px,color:#000

&#x20;   style POD fill:#D3F9D8,stroke:#2B8A3E,stroke-width:3px,color:#000

&#x20;   style PVC fill:#FFF3BF,stroke:#F08C00,stroke-width:2px,color:#000

```



| Resource | Configuration |

|---|---|

| 📦 Deployment | `foodbridge` |

| 🌐 Service | `foodbridge-service` |

| 🔌 Service Type | `NodePort` |

| 🚪 Service Port | `80` |

| 📍 Container Port | `5000` |

| 🎯 NodePort | `30080` |

| 💾 PersistentVolumeClaim | `foodbridge-pvc` |

| 📏 Storage Capacity | `1 GiB` |

| 🔒 Storage Mode | `ReadWriteOnce` |



> 💾 \*\*Data safety:\*\* the app mounts the PVC at `/app/instance`, so your data \*\*survives container replacements and new deployments\*\*.



> ⚠️ \*\*Important:\*\* the existing PVC is \*\*not\*\* a Helm-managed resource. Preserve it during application upgrades and cleanup.



\---



\## ❤️ Health Check



The application exposes a simple health endpoint for monitoring:



```http

GET /health

```



\*\*Expected response:\*\*



```json

{

&#x20; "status": "healthy"

}

```



\---



\## 🚀 Getting Started



\### 📋 Prerequisites



!\[Git](https://img.shields.io/badge/Git-F05032?style=flat-square\&logo=git\&logoColor=white)

!\[Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square\&logo=docker\&logoColor=white)

!\[Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square\&logo=kubernetes\&logoColor=white)

!\[kubectl](https://img.shields.io/badge/kubectl-326CE5?style=flat-square\&logo=kubernetes\&logoColor=white)

!\[Helm](https://img.shields.io/badge/Helm-0F1689?style=flat-square\&logo=helm\&logoColor=white)

!\[Argo CD](https://img.shields.io/badge/Argo%20CD-EF7B4D?style=flat-square\&logo=argo\&logoColor=white)

!\[Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square\&logo=python\&logoColor=white)



\### 1️⃣ Clone the Repository



```bash

git clone https://github.com/rahul702399/foodbridge-gitops-platform.git



cd foodbridge-gitops-platform

```



\### 2️⃣ Install Python Dependencies



```bash

python -m venv venv



source venv/bin/activate



pip install -r requirements.txt

```



> 🪟 On \*\*Windows Git Bash\*\*, activate the environment with:

> ```bash

> source venv/Scripts/activate

> ```



\### 3️⃣ Run Tests



```bash

python -m pytest tests/ -v

```



\### 4️⃣ Build the Docker Image



```bash

docker build -t foodbridge:local .

```



\### 5️⃣ Validate the Helm Chart



```bash

helm lint helm/foodbridge

```



\### 6️⃣ Deploy Using Helm



> For an existing installation, the chart expects the existing `foodbridge-pvc` claim to be present.



```bash

helm upgrade --install foodbridge helm/foodbridge \\

&#x20; --namespace foodbridge \\

&#x20; --create-namespace

```



\### 7️⃣ Verify Kubernetes Resources



```bash

kubectl get pods,svc,pvc -n foodbridge

```



\### 8️⃣ Verify Argo CD



```bash

kubectl get application foodbridge -n argocd

```



\---



\## ✅ Deployment Verification



The deployment was verified with the following results:



| Check | Result |

|---|:-:|

| 🔄 Argo CD synchronization | ✅ \*\*Synced\*\* |

| 💚 Argo CD health | ✅ \*\*Healthy\*\* |

| 📦 Application pod | ✅ \*\*1/1 Running\*\* |

| 🐳 Container image | ✅ \*\*GHCR SHA-tagged image\*\* |

| 🏠 Application home page | ✅ \*\*HTTP 200 OK\*\* |

| ❤️ Health endpoint | ✅ \*\*HTTP 200 OK\*\* |

| 💾 PersistentVolumeClaim | ✅ \*\*Bound\*\* |

| 🌿 Git working tree | ✅ \*\*Clean\*\* after committing the Argo CD manifest |



\---



\## 📸 Screenshots



A visual tour of FoodBridge, from the application itself to the DevOps tooling that deploys it.



\### 🍱 The Application



<table>

&#x20; <tr>

&#x20;   <td align="center" width="50%">

&#x20;     <img src="screenshots/01-foodbridge-homepage.png" alt="FoodBridge Homepage" width="100%"><br>

&#x20;     <b>🏠 Homepage</b><br>

&#x20;     <sub>Landing page of the FoodBridge platform</sub>

&#x20;   </td>

&#x20;   <td align="center" width="50%">

&#x20;     <img src="screenshots/02-donate-food.png" alt="Donate Food" width="100%"><br>

&#x20;     <b>🧑‍🍳 Donate Food</b><br>

&#x20;     <sub>Donors post their surplus food here</sub>

&#x20;   </td>

&#x20; </tr>

&#x20; <tr>

&#x20;   <td align="center" colspan="2">

&#x20;     <img src="screenshots/03-ngo-portal.png" alt="NGO Portal" width="50%"><br>

&#x20;     <b>🏛️ NGO Portal</b><br>

&#x20;     <sub>NGOs discover and collect available donations</sub>

&#x20;   </td>

&#x20; </tr>

</table>



\### 🚀 The DevOps Pipeline



<table>

&#x20; <tr>

&#x20;   <td align="center" width="50%">

&#x20;     <img src="screenshots/04-argocd-dashboard%20%282%29.png" alt="Argo CD Dashboard" width="100%"><br>

&#x20;     <b>🐙 Argo CD Dashboard</b><br>

&#x20;     <sub>Application shown as Synced and Healthy</sub>

&#x20;   </td>

&#x20;   <td align="center" width="50%">

&#x20;     <img src="screenshots/05-github-actions.png" alt="GitHub Actions" width="100%"><br>

&#x20;     <b>⚙️ GitHub Actions</b><br>

&#x20;     <sub>Automated CI/CD workflow runs</sub>

&#x20;   </td>

&#x20; </tr>

&#x20; <tr>

&#x20;   <td align="center" width="50%">

&#x20;     <img src="screenshots/06-kubernetes-resources.png" alt="Kubernetes Resources" width="100%"><br>

&#x20;     <b>☸️ Kubernetes Resources</b><br>

&#x20;     <sub>Pod, Service and PVC running in the foodbridge namespace</sub>

&#x20;   </td>

&#x20;   <td align="center" width="50%">

&#x20;     <img src="screenshots/07-ghcr-container-image.png" alt="GHCR Container Image" width="100%"><br>

&#x20;     <b>📦 GHCR Container Image</b><br>

&#x20;     <sub>Commit-SHA tagged images in GitHub Container Registry</sub>

&#x20;   </td>

&#x20; </tr>

&#x20; <tr>

&#x20;   <td align="center" colspan="2">

&#x20;     <img src="screenshots/08-persistent-storage.png" alt="Persistent Storage" width="50%"><br>

&#x20;     <b>💾 Persistent Storage</b><br>

&#x20;     <sub>PersistentVolumeClaim bound, so data survives pod restarts</sub>

&#x20;   </td>

&#x20; </tr>

</table>



\---



\## 🔮 Future Improvements



```mermaid

mindmap

&#x20; root((🚀 FoodBridge<br/>Roadmap))

&#x20;   📊 Observability

&#x20;     Prometheus

&#x20;     Grafana dashboards

&#x20;   🛡️ Security

&#x20;     Trivy image scanning

&#x20;     Stronger app security

&#x20;     Secrets management

&#x20;   📈 Reliability

&#x20;     Automated rollbacks

&#x20;     Resource autoscaling

&#x20;   🌐 Networking

&#x20;     Ingress

&#x20;     HTTPS

&#x20;   🧪 Quality

&#x20;     More unit tests

&#x20;     Integration tests

```



\- \[ ] 📊 Add \*\*Prometheus and Grafana\*\* monitoring

\- \[ ] 🛡️ Integrate \*\*Trivy\*\* image vulnerability scanning

\- \[ ] ⏪ Configure \*\*automated rollback\*\* strategies

\- \[ ] 📈 Add Kubernetes \*\*resource autoscaling\*\*

\- \[ ] 🌐 Introduce \*\*Ingress and HTTPS\*\*

\- \[ ] 🔐 Add stronger \*\*application security and secrets management\*\*

\- \[ ] 🧪 Expand \*\*application and integration test coverage\*\*



\---



\## 🎓 Learning Outcomes



Through this project, I gained practical, hands-on experience with:



\- 🐍 Building and containerizing Python applications

\- ⚙️ Designing automated CI/CD pipelines

\- 🏷️ Publishing and versioning Docker images

\- ⛵ Managing Kubernetes resources using Helm

\- 🔄 Implementing GitOps with Argo CD

\- 🤖 Automating deployments straight from Git commits

\- 💾 Managing persistent storage in Kubernetes

\- 🔧 Troubleshooting real deployment and synchronization issues



\---



\## 🔗 Project Links



| | Link |

|:-:|---|

| 🐙 \*\*GitHub Repository\*\* | \[rahul702399/foodbridge-gitops-platform](https://github.com/rahul702399/foodbridge-gitops-platform) |

| 🐳 \*\*Docker Image (GHCR)\*\* | \[Packages](https://github.com/rahul702399/foodbridge-gitops-platform/packages) |



\---



<div align="center">



\### 🍱 \*\*FoodBridge: Rescue Food, Feed Communities.\*\*



\*Built as a hands-on DevOps and GitOps learning project.\*



⭐ If you like this project, give it a star on GitHub! ⭐



</div>

