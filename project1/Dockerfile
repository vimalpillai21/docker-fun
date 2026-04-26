FROM ubuntu:latest

LABEL version="0.0.1"
LABEL maintainer="vimalpillai47@gmail.com"

RUN apt update && apt upgrade -y

RUN apt install nginx -y

EXPOSE 80

CMD ["nginx", "-g" ,"daemon off;"]