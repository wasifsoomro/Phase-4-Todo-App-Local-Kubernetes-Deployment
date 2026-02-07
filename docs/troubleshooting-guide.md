# Troubleshooting Guide for Todo Chatbot Kubernetes Deployment

This guide covers common issues and solutions when deploying the Todo Chatbot application to Kubernetes.

## Table of Contents
- [Docker Issues](#docker-issues)
- [Minikube Issues](#minikube-issues)
- [Helm Issues](#helm-issues)
- [Application Issues](#application-issues)
- [Network Issues](#network-issues)
- [Database Connectivity](#database-connectivity)
- [Authentication Issues](#authentication-issues)

## Docker Issues

### Issue: Docker daemon not accessible
**Problem**: Docker build commands fail with "Cannot connect to the Docker daemon"
**Solution**:
1. Ensure Docker Desktop is running
2. On Windows/Mac, make sure Docker Desktop has sufficient resources allocated
3. Try restarting Docker Desktop

### Issue: Insufficient disk space during build
**Problem**: Docker build fails with "no space left on device"
**Solution**:
1. Clean up unused Docker images: `docker system prune -a`
2. Increase Docker disk allocation in Docker Desktop settings

### Issue: Multi-stage build taking too long
**Problem**: Docker build is slow or times out
**Solution**:
1. Use Docker BuildKit: `DOCKER_BUILDKIT=1 docker build ...`
2. Consider using a registry closer to your location

## Minikube Issues

### Issue: Minikube fails to start with memory errors
**Problem**: `minikube start` fails with insufficient memory errors
**Solution**:
```bash
# Adjust resources to fit your system
minikube start --cpus=2 --memory=4096 --disk-size=10g

# Or use a different driver
minikube start --driver=hyperv  # On Windows
minikube start --driver=virtualbox  # If available
```

### Issue: Minikube VM stuck in "Starting" state
**Problem**: `minikube start` hangs or takes very long
**Solution**:
```bash
# Delete and recreate
minikube delete
minikube start --vm-driver=docker
```

### Issue: Unable to connect to Minikube cluster
**Problem**: `kubectl` commands fail to connect
**Solution**:
```bash
# Ensure kubectl context is set correctly
kubectl config use-context minikube

# Check status
minikube status
```

## Helm Issues

### Issue: Helm install fails with "already exists" error
**Problem**: `helm install` fails because resources already exist
**Solution**:
```bash
# Uninstall existing release
helm uninstall <release-name> --namespace <namespace>

# Or upgrade instead
helm upgrade <release-name> charts/todo-app --namespace <namespace> --create-namespace
```

### Issue: Helm template validation errors
**Problem**: Helm install fails with template validation errors
**Solution**:
```bash
# Validate template before installing
helm template test-release charts/todo-app --namespace <namespace>

# Check for syntax errors in templates
helm lint charts/todo-app
```

### Issue: Values not applied correctly
**Problem**: Custom values in values.yaml not being applied
**Solution**:
```bash
# Explicitly pass values file
helm install <release-name> charts/todo-app -f custom-values.yaml --namespace <namespace>

# Or set individual values
helm install <release-name> charts/todo-app --set frontend.replicaCount=2 --namespace <namespace>
```

## Application Issues

### Issue: Pods stuck in CrashLoopBackOff
**Problem**: Application pods continuously restart
**Solution**:
```bash
# Check pod logs
kubectl logs -f deployment/<app-name> --namespace <namespace>

# Check pod status and events
kubectl describe pod <pod-name> --namespace <namespace>

# Check if resource limits are too restrictive
kubectl top pods --namespace <namespace>
```

### Issue: Application fails to start
**Problem**: Pods show as Running but application is inaccessible
**Solution**:
1. Check liveness/readiness probe configuration
2. Verify environment variables are set correctly
3. Check if the application is listening on the correct port

### Issue: High CPU or Memory usage
**Problem**: Application consuming more resources than expected
**Solution**:
```bash
# Check current resource usage
kubectl top pods --namespace <namespace>

# Adjust resource limits in values.yaml
# Increase if needed, but be mindful of cluster capacity
```

## Network Issues

### Issue: Cannot access application from outside cluster
**Problem**: Services are running but inaccessible from host
**Solution**:
```bash
# For ClusterIP services, use port forwarding
kubectl port-forward svc/<service-name> 3000:<port> --namespace <namespace>

# For LoadBalancer services, get external IP
kubectl get svc --namespace <namespace>
```

### Issue: Ingress not routing traffic correctly
**Problem**: Ingress is configured but requests don't reach services
**Solution**:
```bash
# Check ingress configuration
kubectl get ingress --namespace <namespace>
kubectl describe ingress <ingress-name> --namespace <namespace>

# Verify ingress controller is running
kubectl get pods -n ingress-nginx

# For Minikube, ensure ingress addon is enabled
minikube addons enable ingress
```

### Issue: Service-to-service communication fails
**Problem**: Frontend cannot reach backend service
**Solution**:
```bash
# Verify service names and ports
kubectl get svc --namespace <namespace>

# Test connectivity from inside a pod
kubectl run test --image=curlimages/curl -it --rm --restart=Never --namespace <namespace> -- curl -v http://<service-name>:<port>/health
```

## Database Connectivity

### Issue: Application cannot connect to database
**Problem**: Application logs show database connection errors
**Solution**:
1. Verify database URL secret is correctly set
2. Check if database is accessible from within cluster
3. Ensure network policies aren't blocking database access

### Issue: Database credentials not working
**Problem**: Authentication failures with database
**Solution**:
```bash
# Verify secrets are correctly encoded (base64)
kubectl get secret <secret-name> --namespace <namespace> -o yaml

# Decode to verify content (be careful with sensitive data)
kubectl get secret <secret-name> --namespace <namespace> -o jsonpath='{.data.database-url}' | base64 -d
```

## Authentication Issues

### Issue: JWT authentication failing
**Problem**: Users cannot authenticate or sessions are not persistent
**Solution**:
1. Verify JWT secret is correctly configured
2. Check if CORS settings are properly configured
3. Ensure frontend and backend are using consistent authentication headers

### Issue: Session cookies not working
**Problem**: Sessions not persisting across requests
**Solution**:
1. Check SameSite and Secure cookie attributes
2. Verify domain/path settings for cookies
3. Ensure HTTPS is used in production environments

## Additional Debugging Steps

### General debugging commands:
```bash
# Get detailed information about resources
kubectl describe <resource-type> <resource-name> --namespace <namespace>

# Check cluster events
kubectl get events --namespace <namespace> --sort-by='.lastTimestamp'

# Log into a pod for debugging
kubectl exec -it <pod-name> --namespace <namespace> -- /bin/sh

# Port forward to access services locally
kubectl port-forward <pod-name> --namespace <namespace> <local-port>:<pod-port>
```

### Resource validation:
```bash
# Validate YAML files
kubectl apply --dry-run=client -f <file.yaml>

# Check for deprecated API versions
kubectl get events --namespace <namespace> --field-selector reason=DeprecatedAPIWarning
```