# Built from the REPO ROOT (see cloudbuild.yaml), because orders needs libs/common.
FROM python:3.12-slim

ARG REVISION=unknown
LABEL vcs.path=services/orders \
      org.opencontainers.image.revision=$REVISION

WORKDIR /srv
COPY libs/common /deps/common
RUN pip install --no-cache-dir /deps/common
COPY services/orders/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY services/orders/app ./app

USER 10001
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
