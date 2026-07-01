# api-service - a minimal FastAPI app.
#
# This service exists to demonstrate the GitOps promotion flow: the exact
# same container image runs unmodified in dev/staging/prod. The only thing
# that changes between environments is the ENVIRONMENT env var, injected by
# the Kustomize overlay for that environment (see gitops/envs/<env>/).
import os

from fastapi import FastAPI

app = FastAPI()

SERVICE_NAME = "api-service"
VERSION = "0.1.0"

# Defaults to "local" so this also works with plain `uvicorn main:app`
# or `docker run` outside of Kubernetes, with no env var set.
ENVIRONMENT = os.getenv("ENVIRONMENT", "local")


@app.get("/")
def root():
    return {"service": SERVICE_NAME, "version": VERSION, "environment": ENVIRONMENT}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/tasks")
def tasks():
    # Hardcoded on purpose - this demo has no database.
    return {
        "tasks": [
            {"id": 1, "title": "Set up local Kubernetes cluster", "done": True},
            {"id": 2, "title": "Install ArgoCD", "done": True},
            {"id": 3, "title": "Promote api-service to staging", "done": False},
        ]
    }
