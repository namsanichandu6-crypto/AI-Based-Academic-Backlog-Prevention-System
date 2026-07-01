# Deployment Guide

## Streamlit Cloud Deployment (Recommended)

### Step 1: Prepare Your Repository

```bash
git add .
git commit -m "Prepare for deployment"
git push origin main
```

### Step 2: Create Streamlit Account

1. Visit [streamlit.io](https://streamlit.io)
2. Sign up with GitHub account
3. Authorize GitHub access

### Step 3: Deploy Application

1. Click "New app"
2. Select repository: `AI-Based-Academic-Backlog-Prevention-System`
3. Select branch: `main`
4. Set main file path: `app.py`
5. Click "Deploy"

### Step 4: Configure Secrets

1. Go to App settings (gear icon)
2. Click "Secrets" in the sidebar
3. Add the following:

```toml
AZURE_OPENAI_API_KEY = "your_api_key"
AZURE_OPENAI_ENDPOINT = "https://your-resource.openai.azure.com/"
AZURE_OPENAI_DEPLOYMENT = "your_deployment_name"
AZURE_OPENAI_API_VERSION = "2023-05-15"
```

### Step 5: Monitor Deployment

- App will deploy within 2-3 minutes
- Check logs for errors
- Access app via shared URL

---

## Heroku Deployment

### Step 1: Create Heroku Account

1. Visit [heroku.com](https://heroku.com)
2. Create free account
3. Install Heroku CLI

### Step 2: Create Procfile

Create `Procfile` in project root:

```
web: streamlit run --server.port $PORT --server.address "0.0.0.0" app.py
```

### Step 3: Create runtime.txt

```
python-3.9.16
```

### Step 4: Create setup.sh

```bash
mkdir -p ~/.streamlit/
echo "
[logger]
equal_columns=true
[client]
" > ~/.streamlit/config.toml
```

### Step 5: Deploy

```bash
heroku login
heroku create your-app-name
heroku config:set AZURE_OPENAI_API_KEY="your_key"
heroku config:set AZURE_OPENAI_ENDPOINT="your_endpoint"
heroku config:set AZURE_OPENAI_DEPLOYMENT="your_deployment"
git push heroku main
```

### Step 6: Monitor Logs

```bash
heroku logs --tail
```

---

## AWS EC2 Deployment

### Step 1: Launch EC2 Instance

1. Go to AWS Console
2. Launch Ubuntu 20.04 LTS instance
3. Configure security groups (allow ports 22, 80, 443, 8501)
4. Create and download key pair

### Step 2: Connect to Instance

```bash
chmod 400 your-key.pem
ssh -i your-key.pem ubuntu@your-instance-ip
```

### Step 3: Install Dependencies

```bash
sudo apt update
sudo apt install python3.9 python3-pip git

# Install Streamlit
pip3 install streamlit

# Clone repository
git clone https://github.com/namsanichandu6-crypto/AI-Based-Academic-Backlog-Prevention-System.git
cd AI-Based-Academic-Backlog-Prevention-System

# Install requirements
pip3 install -r requirements.txt
```

### Step 4: Configure Environment

```bash
echo 'AZURE_OPENAI_API_KEY=your_key' > .env
echo 'AZURE_OPENAI_ENDPOINT=your_endpoint' >> .env
echo 'AZURE_OPENAI_DEPLOYMENT=your_deployment' >> .env
```

### Step 5: Create Systemd Service

```bash
sudo nano /etc/systemd/system/backlog-predictor.service
```

Add:

```ini
[Unit]
Description=Backlog Predictor AI
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/AI-Based-Academic-Backlog-Prevention-System
ExecStart=/usr/bin/python3 -m streamlit run app.py --server.port 8501
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Step 6: Enable and Start Service

```bash
sudo systemctl daemon-reload
sudo systemctl enable backlog-predictor
sudo systemctl start backlog-predictor
```

### Step 7: Setup Nginx Reverse Proxy

```bash
sudo apt install nginx
sudo nano /etc/nginx/sites-available/default
```

Configure:

```nginx
server {
    listen 80 default_server;
    server_name _;  # or your domain

    location / {
        proxy_pass http://127.0.0.1:8501;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

```bash
sudo systemctl restart nginx
```

---

## Docker Deployment

### Step 1: Create Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py"]
```

### Step 2: Create .dockerignore

```
__pycache__
*.pyc
.env
.git
venv/
*.db
```

### Step 3: Build and Run

```bash
docker build -t backlog-predictor:latest .

docker run -p 8501:8501 \
  -e AZURE_OPENAI_API_KEY="your_key" \
  -e AZURE_OPENAI_ENDPOINT="your_endpoint" \
  -e AZURE_OPENAI_DEPLOYMENT="your_deployment" \
  backlog-predictor:latest
```

### Step 4: Push to Docker Hub

```bash
docker tag backlog-predictor:latest your-username/backlog-predictor:latest
docker push your-username/backlog-predictor:latest
```

---

## Google Cloud Run Deployment

### Step 1: Create Cloud Run Project

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create new project
3. Enable Cloud Run API

### Step 2: Build and Deploy

```bash
# Authenticate
gcloud auth login

# Set project
gcloud config set project YOUR_PROJECT_ID

# Build and deploy
gcloud run deploy backlog-predictor \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### Step 3: Set Environment Variables

```bash
gcloud run services update backlog-predictor \
  --update-env-vars AZURE_OPENAI_API_KEY="your_key" \
  --update-env-vars AZURE_OPENAI_ENDPOINT="your_endpoint" \
  --update-env-vars AZURE_OPENAI_DEPLOYMENT="your_deployment" \
  --region us-central1
```

---

## Performance Optimization for Production

### 1. Enable Caching

```python
import streamlit as st

@st.cache_data
def load_data():
    return get_academic_records()
```

### 2. Database Optimization

```sql
CREATE INDEX idx_student_id ON academic_records(student_id);
CREATE INDEX idx_predictions ON predictions(student_id);
```

### 3. API Rate Limiting

```python
from ratelimit import limits, sleep_and_retry
import time

CALLS_PER_MINUTE = 10

@sleep_and_retry
@limits(calls=CALLS_PER_MINUTE, period=60)
def api_call():
    pass
```

### 4. Load Balancing

- Use Nginx for multiple instances
- Configure sticky sessions
- Health check endpoints

---

## Monitoring & Maintenance

### Health Check

```python
@app.route('/health')
def health():
    return {'status': 'healthy'}, 200
```

### Logging

```bash
# View logs
heroku logs --tail
streamlit run app.py --logger.level=debug
```

### Database Backup

```bash
# Backup
cp database.db database_backup_$(date +%Y%m%d_%H%M%S).db

# Restore
cp database_backup.db database.db
```

---

## Security Checklist

- [ ] Use HTTPS in production
- [ ] Store secrets in environment variables
- [ ] Enable password hashing (bcrypt)
- [ ] Implement rate limiting
- [ ] Regular security updates
- [ ] Database encryption
- [ ] CSRF protection
- [ ] SQL injection prevention
- [ ] XSS prevention
- [ ] Regular backups

---

## Troubleshooting

### App not loading
- Check environment variables
- Verify API credentials
- Check logs

### Database errors
- Verify database permissions
- Check disk space
- Repair database if corrupted

### API timeouts
- Increase timeout values
- Check Azure OpenAI service status
- Implement retry logic

---

**For more help, refer to the main README.md or GitHub Issues**