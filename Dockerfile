FROM python:3.12

RUN pip install poetry==1.8.2

RUN pip install poetry celery[redis,rabbitmq]

RUN apt-get update && apt-get install -y ffmpeg


ENV POETRY_VIRTUALENVS_CREATE=false\
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml .
COPY poetry.lock .

RUN poetry install

COPY . .

CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8000","--reload"]