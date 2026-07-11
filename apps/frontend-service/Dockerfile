# Base image: nginx already built and configured as a web server on top of
# a minimal Alpine Linux. We're not installing nginx ourselves - we're
# customizing an image that already has it, which is why this Dockerfile is
# so short compared to api-service's.
FROM nginx:1.27-alpine

# Replace the default nginx config with ours (adds the /api/ reverse proxy).
# This exact path (/etc/nginx/conf.d/default.conf) is where the base image's
# own default site config lives - overwriting it replaces nginx's built-in
# "Welcome to nginx" page config with our own server block.
COPY nginx.conf /etc/nginx/conf.d/default.conf

# The static site nginx serves. This path matches the `root` directive set
# inside nginx.conf above - nginx serves whatever it finds here.
COPY index.html /usr/share/nginx/html/index.html

# Documents that this container listens on port 80 (matches nginx.conf's
# `listen 80;`). Like api-service's Dockerfile, this is metadata only - the
# actual port mapping happens at `docker run -p` or in the Kubernetes spec.
EXPOSE 80

# No CMD here - the nginx base image already defines its own default CMD
# (starts the nginx process in the foreground), so we simply inherit it.
