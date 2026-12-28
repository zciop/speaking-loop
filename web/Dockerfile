FROM node:22-alpine
WORKDIR /app
COPY package.json ./
RUN npm install
COPY . .
ARG API_UPSTREAM=http://api:8000
ENV API_UPSTREAM=$API_UPSTREAM
RUN npm run build
USER node
EXPOSE 3000
CMD ["npx","next","start","-H","0.0.0.0"]
