## Requirements
- Python 3.12
- Miniconda / Conda

## Install Python using MiniConda
1. Download and install MiniConda from [here](https://www.anaconda.com/docs/getting-started/miniconda/main).
2. Create a new environment using the following command:
```bash
conda create -n mini-rag-app python=3.12
```
3. Activate the environment:
```bash
conda activate mini-rag-app
```
(Optional) Setup your command line interface for better readability:
```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```

## Installation
Install the required packages:
```bash
pip install -r requirements.txt
```

Setup the environment variables:
```bash
cp .env.example .env
```
Set your environment variables in the `.env` file (such as `APP_NAME` and `APP_VERSION`, plus any API keys you add later).

## Run the FastAPI server
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
*(Or run `python main.py` directly, and check `http://127.0.0.1:8000/api/v1/`).*

## POSTMAN Collection
Download the POSTMAN collection from `/assets/mini-rag-app.postman_collection.json`