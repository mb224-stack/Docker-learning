FROM python:3.8-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    pkg-config \
    default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

COPY . .

RUN pip install --no-cache-dir flask mysqlclient

EXPOSE 5002

CMD ["python", "app.py"]




# Stage 1: Build Stage
FROM python:3.8-slim as Build

WORKDIR /app


RUN apt-get update && apt-get install -y \
    build-essential \
    pkg-config \
    default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

    COPY . .

RUN pip install --no-cache-dir flask mysqlclient

#stage 2: Production stage 

FROM python:3.8-slim

WORKDIR /app

COPY --from=Build /app /app

EXPOSE 5002

CMD ["python", "app.py" ]