FROM node:22-alpine

WORKDIR /server

COPY package*.json ./
RUN npm ci --omit=dev
COPY . .

USER node
EXPOSE 3000

ENV PORT=3000
ENV STORE_URL=http://store:4000
ENV LEASE_MS=15000

CMD ["node", "server.js"]