# Small, fast-building image for a demo API - no compiled deps needed.

# Every Dockerfile starts FROM a base image - we don't build Python or
# Linux from scratch. "slim" is a stripped-down Debian-based image with
# just enough OS + Python to run, much smaller than the default "python:3.12"
# image which bundles compilers and docs we don't need.
FROM python:3.12-slim

# Sets the working directory *inside the image* for every instruction that
# follows (COPY, RUN, CMD). Equivalent to `mkdir -p /app && cd /app`, but as
# a persistent image-build instruction rather than a shell command.
WORKDIR /app

# Copy just the dependency list first, before the app code. This is a
# deliberate ordering trick: Docker caches each instruction as a "layer" and
# only re-runs a layer (and everything after it) if its inputs changed. Since
# requirements.txt changes far less often than main.py, this ordering means
# `pip install` is skipped (reused from cache) on every rebuild that only
# touched app code - much faster iteration.
COPY requirements.txt .

# Installs the pinned dependencies from requirements.txt into the image.
# --no-cache-dir tells pip not to keep its download cache afterward, which
# would otherwise bloat the final image size for no runtime benefit.
RUN pip install --no-cache-dir -r requirements.txt

# Now copy the actual application code - this layer changes on almost every
# commit, which is exactly why it's placed last, after the slow/cacheable
# dependency install.
COPY main.py .

# Documents that this container listens on port 8000. This is metadata only
# - it does NOT actually publish the port. The real port mapping happens
# later, at `docker run -p` or in the Kubernetes Service/Deployment spec.
EXPOSE 8000

# The command that runs when a container starts from this image.
# --host 0.0.0.0 is required so the process is reachable from outside the
# container (Docker port mapping, Kubernetes Service) - binding to the
# default 127.0.0.1 would only accept connections from inside the container
# itself, which is unreachable from anywhere else.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
