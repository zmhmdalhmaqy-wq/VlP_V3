#!/usr/bin/env python3
"""
🚀 ELMODMEN HOST - مشغل Termux
يشغل السيرفر والبوت معاً بدون تعارض
"""
import os
import sys
import subprocess
import threading
import time
import signal

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

bot_process = None

def start_bot():
    global bot_process
    time.sleep(3)  # انتظر السيرفر يشتغل أول
    print("🤖 جاري تشغيل البوت...")
    bot_script = os.path.join(BASE_DIR, "telegram_bot.py")
    if not os.path.exists(bot_script):
        print("⚠️ ملف البوت غير موجود")
        return
    bot_process = subprocess.Popen(
        [sys.executable, bot_script],
        stdout=sys.stdout,
        stderr=sys.stderr
    )
    bot_process.wait()

def stop_all(sig, frame):
    print("\n🛑 جاري الإيقاف...")
    if bot_process:
        bot_process.terminate()
    sys.exit(0)

signal.signal(signal.SIGINT, stop_all)
signal.signal(signal.SIGTERM, stop_all)

if __name__ == "__main__":
    print("=" * 50)
    print("  🚀 ELMODMEN HOST")
    print("=" * 50)

    # ابدأ البوت في خيط منفصل
    bot_thread = threading.Thread(target=start_bot, daemon=True)
    bot_thread.start()

    # شغّل Flask
    port = int(os.environ.get("PORT", 5000))
    print(f"🌐 السيرفر: http://0.0.0.0:{port}")
    print(f"🔑 لوحة الأدمن: http://localhost:{port}/admin")
    print(f"👤 المستخدم: elmodmen | كلمة السر: mero1212#")
    print("=" * 50)

    from app import app
    app.run(host="0.0.0.0", port=port, debug=False, threaded=True)
