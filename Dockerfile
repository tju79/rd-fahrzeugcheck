FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask gunicorn
COPY *.py ./
ENV DB_PATH=/data/check.db
VOLUME /data
EXPOSE 8080
# Ein Worker mit mehreren Threads: SQLite bleibt konsistent, mehrere Tablets arbeiten parallel.
CMD ["gunicorn", "-w", "1", "--threads", "8", "-b", "0.0.0.0:8080", "app:app"]
