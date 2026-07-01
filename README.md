# gitops-argocd-platform

A self-contained GitOps platform using ArgoCD to manage two hand-written services
(`api-service`, `frontend-service`) across dev / staging / prod environments using
Kustomize overlays, running entirely on a local Kubernetes cluster (kind).

Status: **work in progress** - Phase 1, scaffolding the two services and repo structure.

A full write-up (architecture diagram, setup steps, promotion workflow, war stories,
what I learned) will be added here as the project is built out. See `CLAUDE.md` for
the full build plan.
