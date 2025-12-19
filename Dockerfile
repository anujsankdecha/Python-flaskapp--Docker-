FROM python:3.10-slim

WORKDIR /app

COPY app.py /app

RUN pip install flask psutil

CMD ["python", "app.py"]

EXPOSE 5000