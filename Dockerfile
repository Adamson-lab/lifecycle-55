FROM python:3.12-slim
RUN useradd -m app
WORKDIR /app
COPY lifecycle lifecycle
COPY lifecycled lifecycled
COPY projects projects
USER app
ENV LIFECYCLE_DB=/data/lifecycle.db
VOLUME /data
HEALTHCHECK CMD python -c "import urllib.request;urllib.request.urlopen('http://localhost:8080/health')"
CMD ["python","-m","lifecycled"]
