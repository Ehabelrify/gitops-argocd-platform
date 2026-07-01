FROM nginx:1.27-alpine

# Replace the default nginx config with ours (adds the /api/ reverse proxy).
COPY nginx.conf /etc/nginx/conf.d/default.conf

# The static site nginx serves.
COPY index.html /usr/share/nginx/html/index.html

EXPOSE 80
