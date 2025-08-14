# 🤖 Trading Alert Bot - TradingView to Telegram

Sistem alert trading otomatis yang mengirimkan notifikasi dari TradingView ke Telegram secara **GRATIS**. Cocok untuk trader IHSG, S&P 500, dan crypto yang ingin mendapat alert real-time tanpa biaya berlangganan.

## 🎯 Fitur Utama

- ✅ **100% GRATIS** - Tidak ada biaya berlangganan
- 📊 **Multi-Market Support** - IHSG, S&P 500, Crypto, Forex
- 🔔 **Real-time Alerts** - Notifikasi instan ke Telegram
- 📈 **Technical Analysis** - RSI, Moving Average, Support/Resistance
- 🎨 **Rich Notifications** - Pesan dengan emoji dan formatting
- 🔒 **Secure Webhook** - Proteksi dengan secret key
- ☁️ **Cloud Deployment** - Deploy gratis di Railway/Render

## 🚀 Quick Start

### 1. Setup Telegram Bot

```bash
# Jalankan script setup
python setup_telegram_bot.py
```

**Manual Setup:**
1. Buka [@BotFather](https://t.me/BotFather) di Telegram
2. Kirim `/newbot`
3. Ikuti instruksi untuk membuat bot
4. Simpan Bot Token yang diberikan
5. Cari bot Anda dan kirim `/start`

### 2. Deploy ke Railway (Gratis)

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template)

**Manual Deploy:**
1. Daftar di [Railway.app](https://railway.app) (gratis)
2. Connect dengan GitHub
3. Fork repository ini
4. Deploy dari GitHub
5. Set environment variables:
   ```
   TELEGRAM_BOT_TOKEN=your_bot_token_here
   TELEGRAM_CHAT_ID=your_chat_id_here
   WEBHOOK_SECRET=trading_alert_secret_2024
   ```

### 3. Setup TradingView

1. Buka TradingView dan login
2. Copy kode dari `pine_script_alert.pine`
3. Buka Pine Editor di TradingView
4. Paste kode dan save sebagai "Trading Alert Bot"
5. Add to chart pada saham/crypto yang ingin dimonitor

### 4. Buat Alert

1. Klik "Alert" di TradingView
2. Pilih "Trading Alert Bot" sebagai condition
3. Set webhook URL: `https://your-app.railway.app/webhook`
4. Paste JSON dari Pine Script ke message box
5. Save alert

## 📊 Konfigurasi Pine Script

### Parameter yang Bisa Diatur:

- **Buy Alert Price**: Harga untuk sinyal beli
- **Sell Alert Price**: Harga untuk sinyal jual  
- **Support Level**: Level support yang dimonitor
- **Resistance Level**: Level resistance yang dimonitor
- **Moving Average**: Panjang periode MA (default: 20)
- **RSI Settings**: Periode dan level overbought/oversold

### Contoh Konfigurasi untuk Saham IHSG:

```pinescript
buy_threshold = 4800    // Beli jika harga turun ke 4800
sell_threshold = 5000   // Jual jika harga naik ke 5000
support_level = 4750    // Monitor break support
resistance_level = 5050 // Monitor break resistance
```

## 📱 Format Pesan Alert

```
🟢 SINYAL BELI 🟢

📊 Symbol: BBRI
💰 Price: 4850
🕒 Time: 2024-01-15 14:30:00

SINYAL BELI TERDETEKSI! Harga mencapai level buy 4800

🤖 Automated Trading Alert System
```

## 🔧 Kustomisasi

### Mengubah Format Pesan

Edit fungsi `format_trading_alert()` di `telegram_trading_bot.py`:

```python
def format_trading_alert(self, alert_data):
    # Kustomisasi format pesan di sini
    message = f"""
🎯 ALERT: {alert_data.get('symbol')}
💰 Price: {alert_data.get('price')}
📈 Action: {alert_data.get('alert_type')}
    """
    return message
```

### Menambah Indikator Baru

Tambahkan di Pine Script:

```pinescript
// Bollinger Bands
bb_upper = ta.bb(close, 20, 2)[0]
bb_lower = ta.bb(close, 20, 2)[2]

// MACD
[macd_line, signal_line, histogram] = ta.macd(close)

// Alert condition
bb_break = close > bb_upper or close < bb_lower
macd_cross = ta.crossover(macd_line, signal_line)
```

## 🛠️ Development

### Local Testing

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export TELEGRAM_BOT_TOKEN="your_token"
export TELEGRAM_CHAT_ID="your_chat_id"
export WEBHOOK_SECRET="your_secret"

# Run locally
python telegram_trading_bot.py
```

### Test Webhook

```bash
# Test alert
curl -X GET http://localhost:5000/test

# Manual webhook test
curl -X POST http://localhost:5000/webhook \
  -H "Content-Type: application/json" \
  -H "X-Webhook-Secret: trading_alert_secret_2024" \
  -d '{"symbol":"BBRI","price":"4850","alert_type":"BUY","message":"Test alert"}'
```

## 🔒 Keamanan

- **Webhook Secret**: Semua request harus menyertakan secret key
- **Environment Variables**: Token dan chat ID disimpan sebagai env vars
- **HTTPS Only**: Webhook hanya menerima HTTPS requests
- **Rate Limiting**: Built-in protection dari spam alerts

## 💰 Biaya

| Platform | Harga | Limit |
|----------|-------|-------|
| Railway | **GRATIS** | 500 jam/bulan |
| Render | **GRATIS** | 750 jam/bulan |
| Telegram Bot | **GRATIS** | Unlimited messages |
| TradingView | **GRATIS** | 1 alert aktif |

**Total Biaya: Rp 0 / bulan** 🎉

## 🆘 Troubleshooting

### Bot Tidak Mengirim Pesan
1. Cek Bot Token dan Chat ID
2. Pastikan sudah mengirim `/start` ke bot
3. Verifikasi environment variables di Railway

### Alert Tidak Trigger
1. Cek Pine Script sudah di-save dan add to chart
2. Verifikasi webhook URL benar
3. Pastikan alert condition sudah tepat

### Webhook Error 401
1. Cek webhook secret di Pine Script
2. Pastikan environment variable `WEBHOOK_SECRET` benar

### Deployment Gagal
1. Cek file `requirements.txt` ada
2. Pastikan `railway.json` dikonfigurasi benar
3. Verifikasi semua environment variables

## 📞 Support

- 🐛 **Bug Report**: Buat issue di GitHub
- 💡 **Feature Request**: Diskusi di GitHub Discussions  
- 📖 **Documentation**: Lihat wiki untuk panduan detail

## 📈 Strategi Trading yang Disarankan

Sebagai trader berpengalaman, saya sarankan kombinasi alert berikut:

### Untuk Saham IHSG:
- **Support/Resistance**: Level psikologis (4800, 5000, dll)
- **Moving Average**: MA 20 untuk trend jangka pendek
- **RSI**: 30/70 untuk oversold/overbought

### Untuk S&P 500:
- **Fibonacci Retracement**: 38.2%, 50%, 61.8%
- **Volume Confirmation**: Alert saat breakout dengan volume tinggi
- **Market Hours**: Filter alert hanya saat market buka

### Untuk Crypto:
- **24/7 Monitoring**: Crypto trading tidak pernah tutup
- **Volatility Alerts**: Alert saat pergerakan > 5%
- **Multiple Timeframes**: Kombinasi 1H, 4H, 1D

## ⚠️ Disclaimer

Bot ini adalah alat bantu untuk analisis teknikal. Keputusan trading tetap menjadi tanggung jawab Anda. Selalu lakukan riset sendiri dan kelola risiko dengan baik.

---

**Dibuat dengan ❤️ oleh Trader Professional untuk komunitas trading Indonesia**