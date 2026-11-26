# Built by GitHub Actions (.github/workflows/build-search.yml), context services/search.
FROM node:22-slim
WORKDIR /srv
COPY package.json ./
RUN npm install --omit=dev --no-audit --no-fund
COPY src ./src
USER 10001
EXPOSE 8080
CMD ["node", "src/server.js"]
