# mini-rag

This is a minimal implementation of the RAG model for question answering.

# Requirements

Python 3.8 or later

Install Python using MiniConda.

Download and install MiniConda from here.

Create a new environment using the following command:

```bash
conda create -n mini-rag python=3.8
```

Activate the environment:

```bash
conda activate mini-rag- app
```

# (Optional) Setup your command line interface for better readability

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```

# Installation

### Install the required packages

```bash
pip install -r requirements.txt
```

### Setup the environment variables

```bash
cp .env.example .env
```

Set your environment variables in the `.env` file, like the `OPENAI_API_KEY` value.