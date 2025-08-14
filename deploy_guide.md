# 🚀 Panduan Deployment Trading Alert Bot

Panduan lengkap untuk deploy bot trading alert Anda ke platform gratis dalam 10 menit!

## 🎯 Pilihan Platform Gratis

| Platform | Pros | Cons | Recommended |
|----------|------|------|-------------|
| **Railway** | Setup mudah, auto-deploy | Limit 500 jam/bulan | ⭐⭐⭐⭐⭐ |
| **Render** | 750 jam gratis | Startup lebih lambat | ⭐⭐⭐⭐ |
| **Heroku** | Populer | Tidak gratis lagi | ❌ |

## 🚂 Deployment ke Railway (Recommended)

### Langkah 1: Persiapan

1. **Daftar Railway**
   - Kunjungi [railway.app](https://railway.app)
   - Sign up dengan GitHub (gratis)
   - Verifikasi email

2. **Fork Repository**
   - Fork repository ini ke GitHub Anda
   - Clone ke komputer lokal (opsional)

### Langkah 2: Deploy

1. **Buat Project Baru**
   ```
   1. Login ke Railway dashboard
   2. Klik "New Project"
   3. Pilih "Deploy from GitHub repo"
   4. Pilih repository yang sudah di-fork
   ```

2. **Konfigurasi Environment Variables**
   ```
   Settings → Variables → Add Variable
   
   TELEGRAM_BOT_TOKEN=1234567890:ABCDEF...
   TELEGRAM_CHAT_ID=123456789
   WEBHOOK_SECRET=trading_alert_secret_2024
   ```

3. **Deploy Otomatis**
   - Railway akan otomatis build dan deploy
   - Tunggu hingga status "Active"
   - Catat URL aplikasi: `https://your-app.railway.app`

### Langkah 3: Verifikasi

```bash
# Test health check
curl https://your-app.railway.app/

# Test alert
curl https://your-app.railway.app/test
```

## 🎨 Deployment ke Render

### Langkah 1: Setup

1. **Daftar Render**
   - Kunjungi [render.com](https://render.com)
   - Sign up dengan GitHub

2. **Buat Web Service**
   ```
   Dashboard → New → Web Service
   Connect GitHub repository
   ```

### Langkah 2: Konfigurasi

```yaml
# Build & Deploy Settings
Build Command: pip install -r requirements.txt
Start Command: gunicorn --bind 0.0.0.0:$PORT telegram_trading_bot:app

# Environment Variables
TELEGRAM_BOT_TOKEN=your_token
TELEGRAM_CHAT_ID=your_chat_id  
WEBHOOK_SECRET=trading_alert_secret_2024
```

### Langkah 3: Deploy

- Klik "Create Web Service"
- Tunggu build selesai (5-10 menit)
- Aplikasi akan tersedia di URL yang diberikan

## ⚙️ Konfigurasi Environment Variables

### 1. Telegram Bot Token
```bash
# Dapatkan dari @BotFather
TELEGRAM_BOT_TOKEN=1234567890:ABCDEF1234567890abcdef1234567890ABC
```

### 2. Chat ID
```bash
# Jalankan script setup atau manual
python setup_telegram_bot.py

# Atau manual: kirim /start ke bot, lalu cek
# https://api.telegram.org/bot<TOKEN>/getUpdates
TELEGRAM_CHAT_ID=123456789
```

### 3. Webhook Secret
```bash
# Untuk keamanan webhook
WEBHOOK_SECRET=trading_alert_secret_2024
```

## 🔧 Troubleshooting Deployment

### Build Failed
```bash
# Cek requirements.txt ada dan benar
Flask==3.0.0
requests==2.31.0
gunicorn==21.2.0

# Pastikan tidak ada typo di nama file
telegram_trading_bot.py  # ✅ Benar
telegram_trading_bot.py  # ❌ Salah (spasi hidden)
```

### Application Error
```bash
# Cek logs di platform
Railway: Deployments → View Logs
Render: Logs tab

# Common issues:
1. Environment variables tidak di-set
2. Port binding salah
3. Import error
```

### Webhook 401 Unauthorized
```bash
# Cek webhook secret match
Pine Script: "secret": "trading_alert_secret_2024"
Environment: WEBHOOK_SECRET=trading_alert_secret_2024
```

## 📊 Monitoring & Maintenance

### 1. Health Check
```bash
# Setup monitoring
curl -I https://your-app.railway.app/
# Status: 200 OK = Healthy
```

### 2. Log Monitoring
```python
# Built-in logging di aplikasi
logger.info("Alert received")
logger.error("Failed to send message")
```

### 3. Uptime Monitoring (Opsional)
- [UptimeRobot](https://uptimerobot.com) - Gratis
- [Pingdom](https://pingdom.com) - Trial
- Setup ping setiap 5 menit ke health endpoint

## 🔄 Update & Maintenance

### Auto Deploy (Recommended)
```bash
# Setiap push ke main branch akan auto-deploy
git add .
git commit -m "Update alert conditions"  
git push origin main
```

### Manual Deploy
```bash
# Railway: Redeploy dari dashboard
# Render: Auto-deploy dari GitHub
```

### Rollback
```bash
# Railway: Deployments → Previous version → Redeploy
# Render: Manual redeploy dari commit sebelumnya
```

## 💡 Tips Optimasi

### 1. Resource Usage
```python
# Gunakan gunicorn dengan 1 worker untuk free tier
gunicorn --workers=1 --bind 0.0.0.0:$PORT telegram_trading_bot:app
```

### 2. Keep-Alive
```python
# Tambahkan endpoint untuk keep app awake
@app.route('/ping')
def ping():
    return 'pong'
```

### 3. Caching
```python
# Cache response untuk mengurangi load
from functools import lru_cache

@lru_cache(maxsize=100)
def get_market_data():
    # Your code here
    pass
```

## 🎯 Checklist Deployment

- [ ] Bot Telegram sudah dibuat di @BotFather
- [ ] Chat ID sudah didapat (kirim /start ke bot)
- [ ] Repository sudah di-fork ke GitHub
- [ ] Platform deployment dipilih (Railway/Render)
- [ ] Environment variables sudah di-set
- [ ] Aplikasi berhasil deploy (status Active)
- [ ] Health check endpoint berfungsi (`/`)
- [ ] Test alert endpoint berfungsi (`/test`)
- [ ] Pine Script sudah di-upload ke TradingView
- [ ] Alert TradingView sudah dikonfigurasi dengan webhook URL
- [ ] Test alert dari TradingView berhasil

## 🆘 Bantuan Lebih Lanjut

### Railway Support
- [Railway Docs](https://docs.railway.app)
- [Railway Discord](https://discord.gg/railway)

### Render Support  
- [Render Docs](https://render.com/docs)
- [Render Community](https://community.render.com)

### Bot Issues
- Cek logs aplikasi untuk error details
- Verifikasi semua environment variables
- Test manual dengan curl commands

---

**🎉 Selamat! Bot trading alert Anda sudah live dan siap mengirim notifikasi 24/7!**