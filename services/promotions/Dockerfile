# promotions. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
# Built with the literal context of its folder (see cloudbuild.yaml).
FROM node:22-slim
ARG REVISION=unknown
LABEL org.opencontainers.image.revision=$REVISION
WORKDIR /srv
COPY package.json ./
RUN npm install --omit=dev --no-audit --no-fund
COPY src ./src
USER 10001
EXPOSE 8080
CMD ["node", "src/server.js"]
