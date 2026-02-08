# Todo Chatbot Helm Chart

This Helm chart deploys the Todo Chatbot application to Kubernetes. The application consists of a frontend (Next.js) and backend (FastAPI) component.

## Chart Structure

```
todo-chatbot/
├── Chart.yaml          # Chart metadata
├── values.yaml         # Default configuration values
├── templates/          # Kubernetes manifest templates
│   ├── frontend-deployment.yaml    # Frontend deployment definition
│   ├── frontend-service.yaml       # Frontend service definition
│   ├── backend-deployment.yaml     # Backend deployment definition
│   ├── backend-service.yaml        # Backend service definition
│   ├── _helpers.tpl                # Template helper functions
│   ├── NOTES.txt                   # Post-installation notes
│   └── tests/                      # Test templates
└── .helmignore       # Files to ignore when packaging the chart
```

## Configuration

The following table lists the configurable parameters of the todo-chatbot chart and their default values.

### Frontend Configuration

| Parameter | Description | Default |
|-----------|-------------|---------|
| `frontend.replicaCount` | Number of frontend pods to run | `1` |
| `frontend.image.repository` | Frontend image repository | `"todo-frontend"` |
| `frontend.image.pullPolicy` | Frontend image pull policy | `"IfNotPresent"` |
| `frontend.image.tag` | Frontend image tag | `"latest"` |
| `frontend.service.type` | Frontend service type | `"ClusterIP"` |
| `frontend.service.port` | Frontend service port | `80` |
| `frontend.service.targetPort` | Frontend target port | `3000` |
| `frontend.resources` | CPU/Memory resource requests/limits | `{}` |
| `frontend.autoscaling.enabled` | Enable autoscaling for frontend | `false` |

### Backend Configuration

| Parameter | Description | Default |
|-----------|-------------|---------|
| `backend.replicaCount` | Number of backend pods to run | `1` |
| `backend.image.repository` | Backend image repository | `"todo-backend"` |
| `backend.image.pullPolicy` | Backend image pull policy | `"IfNotPresent"` |
| `backend.image.tag` | Backend image tag | `"latest"` |
| `backend.service.type` | Backend service type | `"ClusterIP"` |
| `backend.service.port` | Backend service port | `8080` |
| `backend.service.targetPort` | Backend target port | `8080` |
| `backend.resources` | CPU/Memory resource requests/limits | `{}` |
| `backend.autoscaling.enabled` | Enable autoscaling for backend | `false` |

## Installing the Chart

To install the chart with the release name `my-release`:

```bash
helm install my-release .
```

The command deploys the Todo Chatbot application on the Kubernetes cluster in the default configuration. The [configuration](#configuration) section lists the parameters that can be configured during installation.

## Uninstalling the Chart

To uninstall/delete the `my-release` deployment:

```bash
helm delete my-release
```

This removes all the Kubernetes components associated with the chart and deletes the release.

## Values Override Example

To override the default values, create a custom `values.yaml` file and use it during installation:

```bash
helm install my-release . -f custom-values.yaml
```

Or override individual values directly:

```bash
helm install my-release . --set frontend.replicaCount=2 --set backend.replicaCount=2
```