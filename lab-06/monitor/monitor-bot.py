import os
import asyncio
import psutil
import platform

from datetime import datetime
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

# Lay thong tin tu bien moi truong
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

INTERVAL = 60


def get_system_info():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()

    # Windows: su dung o dia hien tai
    disk_path = os.environ.get("SystemDrive", "C:") + "\\"
    disk = psutil.disk_usage(disk_path)

    network = psutil.net_io_counters()

    current_time = datetime.now().strftime(
        "%d/%m/%Y %H:%M:%S"
    )

    return f"""
SYSTEM MONITOR

Time: {current_time}
Computer: {platform.node()}
OS: {platform.system()}

CPU Usage: {cpu}%

RAM Usage: {memory.percent}%
RAM Total: {memory.total / (1024 ** 3):.2f} GB

Disk Usage: {disk.percent}%
Disk Total: {disk.total / (1024 ** 3):.2f} GB

Network:
Bytes Sent: {network.bytes_sent}
Bytes Received: {network.bytes_recv}
"""


async def start_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "Telegram System Monitor da hoat dong!\n"
        "Su dung /status de xem thong tin he thong."
    )


async def status_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = await asyncio.to_thread(get_system_info)
    await update.message.reply_text(message)


async def send_monitor_message(application):
    """Gui thong tin he thong theo chu ky."""

    while True:
        try:
            message = await asyncio.to_thread(
                get_system_info
            )

            await application.bot.send_message(
                chat_id=CHAT_ID,
                text=message
            )

        except Exception as error:
            print("Loi gui Telegram:", error)

        await asyncio.sleep(INTERVAL)


async def post_init(application):
    """Khoi dong tac vu giam sat sau khi bot san sang."""

    application.create_task(
        send_monitor_message(application)
    )


def main():
    if not BOT_TOKEN or not CHAT_ID:
        raise RuntimeError(
            "Can thiet lap TELEGRAM_BOT_TOKEN va TELEGRAM_CHAT_ID"
        )

    application = (
        Application.builder()
        .token(BOT_TOKEN)
        .post_init(post_init)
        .build()
    )

    application.add_handler(
        CommandHandler("start", start_command)
    )

    application.add_handler(
        CommandHandler("status", status_command)
    )

    print("Telegram Monitor Bot dang chay...")

    application.run_polling()


if __name__ == "__main__":
    main()
