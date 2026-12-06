# mini-rag

This is a minimal implementation of the RAG model for question answering.

# Requirements
Python 3.8 or later
Install Python using MiniConda
Download and install MiniConda from here
Create a new environment using the following command:
$ conda create -n mini-rag python=3.8
Activate the environment:
$ conda activate mini-rag-appstudo 
$ cd src
$ cd .. ارجع مجلد واحد للخلف
$docker compose -f Docker/docker-compose.yaml ps
# (Optional) Setup you command line interface for better readability
'''bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
'''
# Installation
### Install the required packages
$ pip install -r requirements.txt
### Setup the environment variables
$ cp .env.example .env
Set your environment variables in the .env file. Like OPENAI_API_KEY value.

## RUN THE FASTAPI SERVER
$uvicorn main:app --reload --host 0.0.0.0 --port 5000

## POSTMAN Collection
$ dowenload the postman collection from [/mnt/d/Mini_Rag/mini-rag-app/assets 
$ mini-rag-app.postman_collection.json]
(/mnt/d/Mini_Rag/mini-rag-app/assets/mini-rag-app.postman_collection.json)
## path mongodb-data 
$ /home/ali/mongodb-data

## opend and stop mongodb
$ docker start mongodb
$ docker stop mongodb
## الدخول إلى MongoDB Shell والتعامل مع قاعدة البيانات: 
$ docker exec -it mongodb mongosh


## Run Docker Compose Services
$ cd docker
$ cp .env.example .env
$ update .env with your credentials

$ cd docker
$ sudo docker compose up -d