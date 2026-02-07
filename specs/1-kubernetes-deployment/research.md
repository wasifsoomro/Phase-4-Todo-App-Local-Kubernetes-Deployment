# Research Findings: Phase 4 Kubernetes Deployment

## Decision: Docker Base Images
**Rationale**: Selected Node.js 20-alpine for frontend and Python 3.11-slim for backend to balance size and compatibility
**Alternatives considered**: Node.js 18 vs 20 (chose 20 for latest features), Alpine vs Debian (Alpine smaller but fewer native modules)

## Decision: Kubernetes Resource Configuration
**Rationale**: Set CPU requests to 100m and memory to 256Mi, with limits at 500m CPU and 512Mi memory for frontend; backend gets 150m CPU request, 384Mi memory request, with 750m CPU limit and 768Mi memory limit
**Alternatives considered**: Different resource ratios based on expected load patterns

## Decision: Ingress Controller for Minikube
**Rationale**: Use built-in Minikube ingress addon which installs NGINX ingress controller automatically
**Alternatives considered**: K8s NGINX Ingress Controller vs Traefik vs Cloudflare Tunnel (Minikube addon simplest for local dev)

## Decision: Docker Security Practices
**Rationale**: Use non-root users in containers, multi-stage builds to minimize attack surface, and scan images with Docker Scout
**Alternatives considered**: Different user management strategies and image scanning tools

## Decision: Helm Chart Parameterization
**Rationale**: Expose image tags, replica counts, resource limits, and environment variables as configurable values
**Alternatives considered**: Different levels of parameterization vs opinionated defaults