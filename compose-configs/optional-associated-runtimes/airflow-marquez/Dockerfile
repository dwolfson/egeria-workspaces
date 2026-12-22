FROM docker.io/apache/airflow:3.3.2@sha256:e9982ad3f49a60418622e1baf80c34b0daf3fa5091a336cb5ee61f0cdd189371

USER root

RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates libssl-dev libsasl2-dev libcurl4-openssl-dev gcc make g++ build-essential && apt-get clean && rm -rf /var/lib/apt/lists/*

WORKDIR /tmp

RUN curl -L "https://github.com/confluentinc/librdkafka/archive/refs/tags/v2.0.2.tar.gz" -o librdkafka.tar.gz && tar -xzf librdkafka.tar.gz && cd librdkafka-2.0.2 && ./configure --prefix=/usr && make && make install && cd .. && rm -rf librdkafka*

# pyegeria gets its own virtual environment, /opt/pyegeria, because its dependencies conflict with Airflow 3.3.2's
# constraints (certifi, tornado, click and fastapi).  Use it from a DAG with ExternalPythonOperator or
# @task.external_python(python="/opt/pyegeria/bin/python"); see the README.
RUN mkdir /opt/pyegeria && chown airflow:0 /opt/pyegeria

WORKDIR /opt/airflow
USER airflow

COPY --chown=airflow:0 requirements.txt requirements-pyegeria.txt ./

# The requirements are in requirements*.txt rather than on these lines: an unquoted ">=" here is read by the shell
# as an output redirect, so the minimums were silently dropped (pyegeria 5.4.10 was installed, and the
# providers the image ships were moved back to older versions).  The constraints file must match the base
# image's Airflow (3.3.2) and Python (3.13).
ARG AIRFLOW_CONSTRAINTS=https://raw.githubusercontent.com/apache/airflow/constraints-3.3.2/constraints-3.13.txt
RUN pip install --no-cache-dir -r requirements.txt --constraint "${AIRFLOW_CONSTRAINTS}"

RUN python -m venv /opt/pyegeria \
    && /opt/pyegeria/bin/pip install --no-cache-dir --upgrade pip \
    && /opt/pyegeria/bin/pip install --no-cache-dir -r requirements-pyegeria.txt
