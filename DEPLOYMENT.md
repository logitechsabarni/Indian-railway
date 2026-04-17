# 🚀 Deployment Guide

This guide covers deployment on various platforms.

## Table of Contents
1. [Local Machine](#local-machine)
2. [Streamlit Cloud](#streamlit-cloud)
3. [Heroku](#heroku)
4. [AWS EC2](#aws-ec2)
5. [Google Cloud Run](#google-cloud-run)
6. [Docker](#docker)

---

## Local Machine

### Windows

1. **Open PowerShell or Command Prompt**
2. **Navigate to project directory**
   ```bash
   cd path/to/indian_railway_tracker
   ```

3. **Run setup script**
   ```bash
   python setup.py
   ```

4. **Launch application**
   - Double-click `run.bat` OR
   - Run: `streamlit run indian_railway_app.py`

### macOS/Linux

1. **Open Terminal**
2. **Navigate to project directory**
   ```bash
   cd path/to/indian_railway_tracker
   ```

3. **Make setup script executable**
   ```bash
   chmod +x setup.py
   ```

4. **Run setup script**
   ```bash
   python setup.py
   ```

5. **Launch application**
   - Run: `./run.sh` OR
   - Run: `streamlit run indian_railway_app.py`

---

## Streamlit Cloud (Recommended)

### Prerequisites
- GitHub account
- Project pushed to GitHub

### Steps

1. **Push project to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/your-username/indian-railway-tracker.git
   git push -u origin main
   ```

2. **Visit Streamlit Cloud**
   - Go to: https://share.streamlit.io

3. **Connect Repository**
   - Click "New app"
   - Select GitHub repo
   - Select main branch
   - Set main file path to `indian_railway_app.py`

4. **Deploy**
   - Click "Deploy"
   - Wait for deployment (1-2 minutes)

5. **Access Your App**
   - Get unique URL like: `https://your-repo-name.streamlit.app`

### Secrets Management

Create `.streamlit/secrets.toml` for sensitive data:

```toml
railways_api_key = "your_api_key_here"
db_connection_string = "your_connection_string"
```

---

## Heroku Deployment

### Prerequisites
- Heroku account (free or paid)
- Heroku CLI installed

### Steps

1. **Create Heroku app**
   ```bash
   heroku login
   heroku create your-app-name
   ```

2. **Create Procfile**
   ```
   web: streamlit run indian_railway_app.py --server.port=$PORT --server.address=0.0.0.0
   ```

3. **Create runtime.txt**
   ```
   python-3.10.0
   ```

4. **Create .gitignore**
   ```
   venv/
   __pycache__/
   *.pyc
   .DS_Store
   *.log
   ```

5. **Deploy**
   ```bash
   git add Procfile runtime.txt .gitignore
   git commit -m "Add Heroku deployment files"
   git push heroku main
   ```

6. **View logs**
   ```bash
   heroku logs --tail
   ```

7. **Access your app**
   ```bash
   heroku open
   ```

---

## AWS EC2 Deployment

### Prerequisites
- AWS account
- EC2 instance running Ubuntu 20.04 or higher
- SSH access to instance

### Steps

1. **SSH into EC2 instance**
   ```bash
   ssh -i your-key.pem ec2-user@your-instance-ip
   ```

2. **Update system**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

3. **Install dependencies**
   ```bash
   sudo apt install -y python3.10 python3-pip git nginx
   ```

4. **Clone repository**
   ```bash
   cd /home/ec2-user
   git clone https://github.com/your-username/indian-railway-tracker.git
   cd indian-railway-tracker
   ```

5. **Create virtual environment**
   ```bash
   python3.10 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

6. **Create systemd service**
   ```bash
   sudo tee /etc/systemd/system/railway-app.service > /dev/null <<EOF
   [Unit]
   Description=Indian Railway App
   After=network.target

   [Service]
   Type=simple
   User=ec2-user
   WorkingDirectory=/home/ec2-user/indian-railway-tracker
   ExecStart=/home/ec2-user/indian-railway-tracker/venv/bin/streamlit run indian_railway_app.py --server.port=8501 --server.address=0.0.0.0
   Restart=always

   [Install]
   WantedBy=multi-user.target
   EOF
   ```

7. **Enable and start service**
   ```bash
   sudo systemctl enable railway-app.service
   sudo systemctl start railway-app.service
   ```

8. **Configure Nginx reverse proxy**
   ```bash
   sudo tee /etc/nginx/sites-available/railway-app > /dev/null <<EOF
   server {
       listen 80;
       server_name your-domain.com;

       location / {
           proxy_pass http://localhost:8501;
           proxy_set_header Host \$host;
           proxy_set_header X-Real-IP \$remote_addr;
           proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto \$scheme;
       }

       location /_stcore/stream {
           proxy_pass http://localhost:8501/_stcore/stream;
           proxy_http_version 1.1;
           proxy_set_header Upgrade \$http_upgrade;
           proxy_set_header Connection "upgrade";
       }
   }
   EOF
   ```

9. **Enable Nginx site**
   ```bash
   sudo ln -s /etc/nginx/sites-available/railway-app /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl reload nginx
   ```

10. **Check status**
    ```bash
    sudo systemctl status railway-app.service
    ```

---

## Google Cloud Run Deployment

### Prerequisites
- Google Cloud account
- gcloud CLI installed

### Steps

1. **Create Dockerfile**
   ```dockerfile
   FROM python:3.10-slim

   WORKDIR /app

   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt

   COPY . .

   EXPOSE 8501

   CMD ["streamlit", "run", "indian_railway_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
   ```

2. **Create .dockerignore**
   ```
   venv/
   __pycache__/
   *.pyc
   .git/
   .gitignore
   .DS_Store
   *.log
   ```

3. **Build and deploy**
   ```bash
   gcloud auth login
   gcloud config set project your-project-id
   gcloud run deploy railway-app \
       --source . \
       --platform managed \
       --region us-central1 \
       --allow-unauthenticated
   ```

4. **View logs**
   ```bash
   gcloud run logs read railway-app --limit 50
   ```

---

## Docker Deployment

### Create Docker Image

1. **Create Dockerfile** (as shown in Cloud Run section)

2. **Build image**
   ```bash
   docker build -t railway-app:latest .
   ```

3. **Run container**
   ```bash
   docker run -p 8501:8501 railway-app:latest
   ```

4. **Access app**
   - Open: http://localhost:8501

### Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8501:8501"
    environment:
      - RAILWAYS_API_KEY=your_api_key
    volumes:
      - ./:/app
    restart: always
```

Run with:
```bash
docker-compose up
```

---

## Environment Variables

### Create `.env` file

```bash
RAILWAYS_API_KEY=your_api_key_here
DEBUG=False
LOG_LEVEL=INFO
REFRESH_INTERVAL=30
```

### Access in Python

```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('RAILWAYS_API_KEY')
```

---

## SSL Certificate Setup

### Using Let's Encrypt (Nginx)

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot certonly --nginx -d your-domain.com
sudo systemctl reload nginx
```

---

## Performance Optimization

### 1. Enable Caching
```python
@st.cache_resource
def load_model():
    return DelayPredictionModel()
```

### 2. Streamlit Config

Create `~/.streamlit/config.toml`:

```toml
[client]
maxMessageSize = 200

[server]
maxUploadSize = 200
enableXsrfProtection = true
runOnSave = true

[logger]
level = "info"

[theme]
primaryColor = "#00d4ff"
backgroundColor = "#0e1117"
secondaryBackgroundColor = "#262730"
textColor = "#fafafa"
font = "sans serif"
```

### 3. Database Optimization
- Use connection pooling
- Index frequently queried fields
- Cache query results

---

## Monitoring & Logging

### Monitor with PM2

```bash
npm install -g pm2
pm2 start "streamlit run indian_railway_app.py" --name "railway-app"
pm2 logs railway-app
pm2 restart railway-app
```

### Sentry Integration

```python
import sentry_sdk

sentry_sdk.init(
    "your-sentry-dsn",
    traces_sample_rate=1.0
)
```

---

## Troubleshooting Deployment

### Streamlit Cloud Issues
- Check `Requirements` format (must be single file)
- Verify Python version compatibility
- Check GitHub permissions

### Heroku Issues
- Insufficient dyno hours: Use free tier alternatives
- Dependencies too large: Optimize requirements.txt
- Port binding: Use `$PORT` environment variable

### EC2 Issues
- Security groups: Allow ports 80, 443, 22
- IAM permissions: Grant necessary access
- Disk space: Monitor with `df -h`

### Docker Issues
- Image size: Use slim Python images
- Layer caching: Order Dockerfile correctly
- Port mapping: Use `-p` flag correctly

---

## Scaling & Load Balancing

### Horizontal Scaling
- Run multiple instances
- Use load balancer (Nginx, HAProxy)
- Share session state (Redis)

### Vertical Scaling
- Increase instance resources
- Optimize code
- Cache aggressively

---

## Backup & Disaster Recovery

### Automated Backups

```bash
# Daily backup
0 2 * * * tar -czf /backups/railway-app-$(date +\%Y\%m\%d).tar.gz /path/to/app
```

### Database Backups

```bash
# PostgreSQL backup
pg_dump database_name > backup.sql
```

---

## Continuous Integration/Deployment

### GitHub Actions

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Streamlit Cloud

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run tests
        run: |
          pip install -r requirements.txt
          python -m pytest
      - name: Deploy to Streamlit Cloud
        run: streamlit run indian_railway_app.py
```

---

## Cost Estimation

### Free Tiers
- **Streamlit Cloud**: Free with sharing limitations
- **Heroku**: Free tier (limited hours)
- **AWS**: Free tier (first 12 months)
- **Google Cloud**: $300 credit

### Paid Services
- **Streamlit Cloud**: Pro ($10/month)
- **Heroku**: Eco dyno ($5-50/month)
- **AWS EC2**: t2.micro ($7-15/month)
- **Google Cloud Run**: Pay-per-use

---

## Success Checklist

- [ ] All dependencies installed
- [ ] Environment variables configured
- [ ] API keys secured
- [ ] Database connected (if applicable)
- [ ] SSL certificate configured
- [ ] Monitoring enabled
- [ ] Backups scheduled
- [ ] Team access configured
- [ ] Documentation updated
- [ ] Performance tested

---

**Happy Deploying! 🚀**

For more help, visit the [Streamlit Docs](https://docs.streamlit.io)
