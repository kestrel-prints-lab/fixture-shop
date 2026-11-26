# Pushed manually by testenv/scripts/push-legacy.sh (docker build + docker push).
# Deliberately NO provenance: this is the untagged_image case.
FROM python:3.12-slim
WORKDIR /srv
COPY server.py .
USER 10001
EXPOSE 8080
CMD ["python", "server.py"]
