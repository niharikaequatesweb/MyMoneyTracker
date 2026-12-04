FROM python:3.12-slim
WORKDIR /app
COPY server.py index.html ./
RUN python -m py_compile server.py && useradd --system --uid 10001 app
USER 10001
ENV PORT=10000 PYTHONDONTWRITEBYTECODE=1
EXPOSE 10000
CMD ["python", "server.py"]
