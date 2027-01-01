FROM node:22-alpine

WORKDIR /server

COPY package*.json ./
RUN npm ci --omit=dev
COPY . .

USER node
EXPOSE 3000

CMD ["node", "server.js"]