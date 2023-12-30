import os
import sys
from dataclasses import dataclass

from django.conf import settings
from notifiers.logging import NotificationHandler


@dataclass(frozen=True)
class BaseLogHandlerProvider:
    """The provider is responsible for where the logs will be written"""

    @staticmethod
    def _make_filter(level: str):
        def log_filter(record):
            return record['level'].name == level

        return log_filter

    def add_handler(self, logger_adding_handler, level: str):
        pass


@dataclass(frozen=True)
class FileLogHandlerProvider(BaseLogHandlerProvider):
    path: str

    def add_handler(self, used_logger, level):
        # full path to log file
        path = os.path.join(settings.LOGS_DIR, self.path)
        used_logger.add(
            path,
            level=level,
            rotation="30 days",
            compression="zip",
            format="timestamp: {time}\nrequest_id: {extra[request_id]}\nmessage: {message}\n",
            backtrace=False,
            diagnose=True,
            catch=False,
            enqueue=True,
            # serialize=True,
            # colorize=True,
            filter=self._make_filter(level),
        )


@dataclass(frozen=True)
class StdOutLogHandlerProvider(BaseLogHandlerProvider):
    def add_handler(self, used_logger, level):
        used_logger.add(
            sys.stdout,
            level=level,
            format="timestamp: {time}\nrequest_id: {extra[request_id]}\nmessage: {message}\n",
            backtrace=True,
            diagnose=True,
            catch=False,
            enqueue=True,
            # serialize=True,
            colorize=True,
            filter=self._make_filter(level),
        )


@dataclass(frozen=True)
class TelegramLogHandlerProvider(BaseLogHandlerProvider):
    def add_handler(self, used_logger, level):
        for telegram_id in settings.TELEGRAM_LOGGER_BOT_SUBSCRIBERS:
            telegram_handler: NotificationHandler = NotificationHandler(
                'telegram', defaults={'token': settings.TELEGRAM_LOGGER_BOT_TOKEN, 'chat_id': telegram_id}
            )
            used_logger.add(
                telegram_handler,
                level=level,
                format="{time}\n({level})\n{message}",
                backtrace=False,
                diagnose=True,
                catch=False,
                enqueue=True,
                filter=self._make_filter(level),
            )
