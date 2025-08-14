#!/usr/bin/env python3
"""
Script untuk setup Telegram Bot dan mendapatkan Chat ID
Jalankan script ini setelah membuat bot di @BotFather
"""

import requests
import json
import sys

def get_bot_info(bot_token):
    """Mendapatkan informasi bot"""
    try:
        url = f"https://api.telegram.org/bot{bot_token}/getMe"
        response = requests.get(url)
        
        if response.status_code == 200:
            bot_info = response.json()
            if bot_info['ok']:
                return bot_info['result']
            else:
                print(f"❌ Error: {bot_info['description']}")
                return None
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
        return None

def get_chat_updates(bot_token):
    """Mendapatkan update chat untuk mencari Chat ID"""
    try:
        url = f"https://api.telegram.org/bot{bot_token}/getUpdates"
        response = requests.get(url)
        
        if response.status_code == 200:
            updates = response.json()
            if updates['ok']:
                return updates['result']
            else:
                print(f"❌ Error: {updates['description']}")
                return None
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
        return None

def send_test_message(bot_token, chat_id):
    """Mengirim pesan test"""
    try:
        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        payload = {
            'chat_id': chat_id,
            'text': '🤖 Trading Alert Bot berhasil dikonfigurasi!\n\n✅ Bot siap menerima alert dari TradingView',
            'parse_mode': 'HTML'
        }
        response = requests.post(url, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            if result['ok']:
                print("✅ Pesan test berhasil dikirim!")
                return True
            else:
                print(f"❌ Error mengirim pesan: {result['description']}")
                return False
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
        return False

def main():
    print("🚀 SETUP TELEGRAM TRADING BOT")
    print("=" * 50)
    
    # Langkah 1: Minta Bot Token
    print("\n📋 LANGKAH 1: Dapatkan Bot Token")
    print("1. Buka @BotFather di Telegram")
    print("2. Kirim /newbot")
    print("3. Ikuti instruksi untuk membuat bot")
    print("4. Copy Bot Token yang diberikan")
    
    bot_token = input("\n🔑 Masukkan Bot Token: ").strip()
    
    if not bot_token:
        print("❌ Bot Token tidak boleh kosong!")
        sys.exit(1)
    
    # Verifikasi bot token
    print("\n🔍 Memverifikasi Bot Token...")
    bot_info = get_bot_info(bot_token)
    
    if not bot_info:
        print("❌ Bot Token tidak valid!")
        sys.exit(1)
    
    print(f"✅ Bot berhasil diverifikasi: @{bot_info['username']}")
    
    # Langkah 2: Dapatkan Chat ID
    print("\n📋 LANGKAH 2: Dapatkan Chat ID")
    print("1. Cari bot Anda di Telegram: @" + bot_info['username'])
    print("2. Kirim pesan '/start' ke bot")
    print("3. Tekan Enter untuk melanjutkan...")
    
    input("\n⏳ Tekan Enter setelah mengirim /start ke bot...")
    
    print("\n🔍 Mencari Chat ID...")
    updates = get_chat_updates(bot_token)
    
    if not updates:
        print("❌ Tidak dapat mengambil update!")
        sys.exit(1)
    
    chat_ids = []
    for update in updates:
        if 'message' in update:
            chat_id = update['message']['chat']['id']
            chat_name = update['message']['chat'].get('first_name', 'Unknown')
            if chat_id not in [c['id'] for c in chat_ids]:
                chat_ids.append({
                    'id': chat_id,
                    'name': chat_name,
                    'type': update['message']['chat']['type']
                })
    
    if not chat_ids:
        print("❌ Tidak ditemukan chat ID!")
        print("💡 Pastikan Anda sudah mengirim /start ke bot")
        sys.exit(1)
    
    print(f"\n✅ Ditemukan {len(chat_ids)} chat:")
    for i, chat in enumerate(chat_ids, 1):
        print(f"   {i}. {chat['name']} (ID: {chat['id']}, Type: {chat['type']})")
    
    # Pilih chat ID
    if len(chat_ids) == 1:
        selected_chat = chat_ids[0]
        print(f"\n✅ Menggunakan chat: {selected_chat['name']} (ID: {selected_chat['id']})")
    else:
        while True:
            try:
                choice = int(input(f"\n🎯 Pilih chat (1-{len(chat_ids)}): ")) - 1
                if 0 <= choice < len(chat_ids):
                    selected_chat = chat_ids[choice]
                    break
                else:
                    print("❌ Pilihan tidak valid!")
            except ValueError:
                print("❌ Masukkan angka yang valid!")
    
    # Test kirim pesan
    print("\n📤 Mengirim pesan test...")
    if send_test_message(bot_token, selected_chat['id']):
        print("✅ Setup berhasil!")
    else:
        print("❌ Gagal mengirim pesan test, tapi konfigurasi mungkin tetap benar")
    
    # Tampilkan konfigurasi final
    print("\n" + "=" * 50)
    print("🎉 KONFIGURASI SELESAI!")
    print("=" * 50)
    print(f"Bot Username: @{bot_info['username']}")
    print(f"Bot Token: {bot_token}")
    print(f"Chat ID: {selected_chat['id']}")
    print(f"Chat Name: {selected_chat['name']}")
    
    print("\n📝 ENVIRONMENT VARIABLES:")
    print(f"TELEGRAM_BOT_TOKEN={bot_token}")
    print(f"TELEGRAM_CHAT_ID={selected_chat['id']}")
    print(f"WEBHOOK_SECRET=trading_alert_secret_2024")
    
    print("\n🚀 LANGKAH SELANJUTNYA:")
    print("1. Simpan environment variables di atas")
    print("2. Deploy aplikasi ke Railway/Render")
    print("3. Setup webhook di TradingView dengan URL: https://your-app.railway.app/webhook")
    print("4. Upload Pine Script ke TradingView")
    print("5. Buat alert dengan webhook URL tersebut")

if __name__ == "__main__":
    main()