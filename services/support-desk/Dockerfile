# support-desk. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
# Pushed by hand by testenv/scripts/push-legacy.sh: deliberately NO provenance.
FROM python:3.12-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app

USER 10001
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app.main:app"]
