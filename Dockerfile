FROM python:3.13-slim

WORKDIR /gemini_text

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install ipython


COPY kidaban/scripts/loader.py .
COPY utils/credentials.json .
COPY utils/token.json .