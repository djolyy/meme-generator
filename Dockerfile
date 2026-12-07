FROM python:3.12-slim

WORKDIR /app

# kopira requirements.txt u container, u /app (. je trenutni folder/WORKDIR)
COPY requirements.txt . 

# instalira sve pakete sa spiska u container
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PORT=5000

EXPOSE 5000

CMD ["python", "app.py"]

