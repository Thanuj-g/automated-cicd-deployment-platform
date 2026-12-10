FROM nginx:alpine

# Upgrade Alpine packages to receive security fixes
RUN apk upgrade --no-cache

COPY app/ /usr/share/nginx/html/

COPY nginx/default.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
