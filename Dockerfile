FROM python:3.11.5-slim
LABEL authors="占"

RUN apt-get update

WORKDIR /app

COPY ./requirements.txt .
RUN python3 -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt

COPY ./templates/ ./templates
COPY ./app.py .
COPY ./Generate_files.py .
COPY ./start.sh /

EXPOSE 8080

ENTRYPOINT ["/bin/bash","/start.sh"]