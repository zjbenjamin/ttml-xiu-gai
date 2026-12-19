FROM nginx:alpine

LABEL org.opencontainers.image.source="https://github.com/zjbenjamin/ttml-xiu-gai"
LABEL org.opencontainers.image.title="ttml-xiu-gai"
LABEL org.opencontainers.image.description="在浏览器里为同步歌词加注音、翻译与简繁互转，导出 TTML 或嵌回歌曲"
LABEL org.opencontainers.image.version="3.0.5"

COPY index.html notice.html /usr/share/nginx/html/
COPY assets /usr/share/nginx/html/assets
COPY lyrics /usr/share/nginx/html/lyrics

EXPOSE 80
