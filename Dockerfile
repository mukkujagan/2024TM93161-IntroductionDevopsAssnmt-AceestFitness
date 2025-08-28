FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN apt-get update && apt-get install -y curl bash
RUN pip install -r requirements.txt
EXPOSE 5000
CMD ["python", "app.py"]