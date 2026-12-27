FROM node:22-alpine AS ui
WORKDIR /ui
COPY web/package.json .
RUN npm install --no-package-lock
COPY web .
RUN npm run build

FROM python:3.12-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app app
COPY --from=ui /ui/dist web/dist
USER 10001
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
