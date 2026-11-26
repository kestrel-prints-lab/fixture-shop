# gift-cards. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
# Built from the REPO ROOT (see cloudbuild.yaml), because it installs libs/common.
FROM python:3.12-slim

ARG REVISION=unknown
LABEL vcs.path=services/gift-cards \
      org.opencontainers.image.revision=$REVISION

WORKDIR /srv
COPY libs/common /deps/common
RUN pip install --no-cache-dir /deps/common
COPY services/gift-cards/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY services/gift-cards/app ./app

USER 10001
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app.main:app"]
