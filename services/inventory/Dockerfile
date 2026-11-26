# Built by GitHub Actions (.github/workflows/build-discovered.yml). The build
# context comes from a discovered matrix, so it is NOT statically resolvable.
FROM node:22-slim
WORKDIR /srv
COPY package.json ./
RUN npm install --omit=dev --no-audit --no-fund
COPY src ./src
USER 10001
EXPOSE 8080
CMD ["node", "src/server.js"]
