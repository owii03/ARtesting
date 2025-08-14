import os
import json
import logging
from flask import Flask, request, jsonify
import requests
from datetime import datetime
import threading
import time

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configuration - Akan diisi dari environment variables
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', 'YOUR_BOT_TOKEN_HERE')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID', 'YOUR_CHAT_ID_HERE')
WEBHOOK_SECRET = os.getenv('WEBHOOK_SECRET', 'trading_alert_secret_2024')

class TradingAlertBot:
    def __init__(self, bot_token, chat_id):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.telegram_api = f"https://api.telegram.org/bot{bot_token}"
        
    def send_message(self, message, parse_mode='HTML'):
        """Kirim pesan ke Telegram"""
        try:
            url = f"{self.telegram_api}/sendMessage"
            payload = {
                'chat_id': self.chat_id,
                'text': message,
                'parse_mode': parse_mode
            }
            response = requests.post(url, json=payload, timeout=10)
            
            if response.status_code == 200:
                logger.info("Pesan berhasil dikirim ke Telegram")
                return True
            else:
                logger.error(f"Error mengirim pesan: {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"Exception saat mengirim pesan: {str(e)}")
            return False
    
    def format_trading_alert(self, alert_data):
        """Format pesan alert trading"""
        try:
            symbol = alert_data.get('symbol', 'Unknown')
            price = alert_data.get('price', 'N/A')
            alert_type = alert_data.get('alert_type', 'ALERT')
            timestamp = alert_data.get('timestamp', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
            
            # Format pesan dengan emoji dan styling
            if alert_type.upper() == 'BUY':
                emoji = "🟢"
                action = "SINYAL BELI"
            elif alert_type.upper() == 'SELL':
                emoji = "🔴"
                action = "SINYAL JUAL"
            elif alert_type.upper() == 'BREAKOUT':
                emoji = "🚀"
                action = "BREAKOUT DETECTED"
            elif alert_type.upper() == 'SUPPORT':
                emoji = "🟡"
                action = "SUPPORT LEVEL"
            elif alert_type.upper() == 'RESISTANCE':
                emoji = "🟠"
                action = "RESISTANCE LEVEL"
            else:
                emoji = "⚠️"
                action = "TRADING ALERT"
            
            message = f"""
{emoji} <b>{action}</b> {emoji}

📊 <b>Symbol:</b> {symbol}
💰 <b>Price:</b> {price}
🕒 <b>Time:</b> {timestamp}

{alert_data.get('message', 'Alert triggered based on your Pine Script conditions')}

<i>🤖 Automated Trading Alert System</i>
            """.strip()
            
            return message
            
        except Exception as e:
            logger.error(f"Error formatting message: {str(e)}")
            return f"⚠️ Trading Alert Received\n\nRaw data: {json.dumps(alert_data, indent=2)}"

# Initialize bot
trading_bot = TradingAlertBot(TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID)

@app.route('/', methods=['GET'])
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'active',
        'message': 'Trading Alert Bot is running',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/webhook', methods=['POST'])
def webhook():
    """Endpoint untuk menerima alert dari TradingView"""
    try:
        # Verifikasi secret key untuk keamanan
        provided_secret = request.headers.get('X-Webhook-Secret') or request.json.get('secret')
        
        if provided_secret != WEBHOOK_SECRET:
            logger.warning("Unauthorized webhook attempt")
            return jsonify({'error': 'Unauthorized'}), 401
        
        # Parse data alert
        alert_data = request.json
        logger.info(f"Alert received: {json.dumps(alert_data, indent=2)}")
        
        # Format dan kirim pesan
        formatted_message = trading_bot.format_trading_alert(alert_data)
        success = trading_bot.send_message(formatted_message)
        
        if success:
            return jsonify({'status': 'success', 'message': 'Alert sent to Telegram'})
        else:
            return jsonify({'status': 'error', 'message': 'Failed to send alert'}), 500
            
    except Exception as e:
        logger.error(f"Error processing webhook: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/test', methods=['GET'])
def test_alert():
    """Endpoint untuk test alert"""
    test_data = {
        'symbol': 'BBRI',
        'price': '4850',
        'alert_type': 'BUY',
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'message': 'Test alert - Bot berfungsi dengan baik!'
    }
    
    formatted_message = trading_bot.format_trading_alert(test_data)
    success = trading_bot.send_message(formatted_message)
    
    if success:
        return jsonify({'status': 'success', 'message': 'Test alert sent'})
    else:
        return jsonify({'status': 'error', 'message': 'Failed to send test alert'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)