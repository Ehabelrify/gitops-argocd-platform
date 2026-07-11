# api-service - a minimal FastAPI app.
#
# This service exists to demonstrate the GitOps promotion flow: the exact
# same container image runs unmodified in dev/staging/prod. The only thing
# that changes between environments is the ENVIRONMENT env var, injected by
# the Kustomize overlay for that environment (see gitops/envs/<env>/).

# `os` is Python's standard library module for talking to the operating
# system - here we only use it to read an environment variable.
import os

# FastAPI is the web framework. Importing the `FastAPI` class is the first
# step in any FastAPI app - it's the object you attach routes ("@app.get(...)")
# to and the object a server (uvicorn) runs.
from fastapi import FastAPI

# Instantiate the application. This single `app` object is what uvicorn
# looks for when we later run `uvicorn main:app` - "main" is this file's
# module name, "app" is this variable name.
app = FastAPI()

# Plain constants, not env-driven - these describe the service itself and
# don't change between environments (dev/staging/prod all run "api-service").
SERVICE_NAME = "api-service"
VERSION = "0.1.0"

# os.getenv(key, default) reads an environment variable if it's set, and
# falls back to the given default otherwise. It never raises an error, even
# if ENVIRONMENT is completely unset - that's why it's safer here than
# something like os.environ["ENVIRONMENT"], which would crash the app on
# startup if the variable were missing.
#
# Defaults to "local" so this also works with plain `uvicorn main:app`
# or `docker run` outside of Kubernetes, with no env var set.
ENVIRONMENT = os.getenv("ENVIRONMENT", "local")


# `@app.get("/")` is a decorator: it registers the function right below it
# as the handler for HTTP GET requests to the path "/". FastAPI wires this
# up automatically - you never manually parse the URL or the HTTP method.
@app.get("/")
def root():
    # FastAPI automatically converts a returned Python dict into a JSON
    # HTTP response (with the right Content-Type header) - no manual
    # serialization needed.
    return {"service": SERVICE_NAME, "version": VERSION, "environment": ENVIRONMENT}


# A dedicated health-check endpoint. Kubernetes (or any orchestrator) can
# poll this repeatedly to decide "is this Pod alive and ready to receive
# traffic?" - kept intentionally trivial (no dependency checks) since this
# demo has nothing else to check the health of.
@app.get("/health")
def health():
    return {"status": "ok"}


# Returns a fixed list of demo "tasks" so the frontend has something
# real to fetch and render.
@app.get("/tasks")
def tasks():
    # Hardcoded on purpose - this demo has no database. A real service
    # would query one here instead.
    return {
        "tasks": [
            {"id": 1, "title": "Set up local Kubernetes cluster", "done": True},
            {"id": 2, "title": "Install ArgoCD", "done": True},
            {"id": 3, "title": "Promote api-service to staging", "done": False},
        ]
    }
