FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml ./
COPY speaking_loop ./speaking_loop
RUN pip install --no-cache-dir . && useradd -m app && mkdir /data && chown app:app /data
USER app
ENV SPEAKING_LOOP_DB=/data/speaking-loop.sqlite3 SPEAKING_LOOP_AUTH=required
EXPOSE 8000
CMD ["uvicorn","speaking_loop.api:app","--host","0.0.0.0","--port","8000"]
