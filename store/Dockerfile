FROM node:22-alpine

WORKDIR /server

COPY package*.json ./
RUN npm ci --omit=dev
COPY . .

EXPOSE 4000
ENV PORT=4000
ENV DATA_DIR=/data 

# Contrairement à la gateway | le store doit pouvoir écrire dans /data.
RUN mkdir -p /data && chown node:node /data
USER node
CMD ["node", "server.js"]