FROM python:3.10-slim
LABEL maintainer="Your Name <your.email@example.com>"
LABEL description="Django application for monitoring energy usage"
WORKDIR /app
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt  
COPY . /app/
EXPOSE 8000