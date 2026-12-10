"""ابزارهای ساخت کیبورد (دکمه‌های شیشه‌ای و ریپلای) برای بله."""

class InlineKeyboardBuilder:
    """ابزار ساخت کیبورد شیشه‌ای با پشتیبانی از رنگ (طبق مستندات بله)."""

    def __init__(self):
        self._buttons = []

    def button(self, text: str, callback_data: str | None = None, url: str | None = None, style: str | None = None):
        """اضافه کردن یک دکمه. رنگ‌های مجاز: primary, success, danger"""
        btn = {"text": text}
        if callback_data:
            btn["callback_data"] = callback_data
        if url:
            btn["url"] = url
        if style:
            btn["style"] = style  # طبق مستندات بله
        self._buttons.append(btn)
        return self

    def row(self, *buttons):
        self._buttons.append(list(buttons))
        return self

    def build(self) -> dict:
        if self._buttons and isinstance(self._buttons[0], list):
            keyboard = self._buttons
        else:
            keyboard = [[btn] for btn in self._buttons]
        return {"inline_keyboard": keyboard}


class ReplyKeyboardBuilder:
    """ابزار ساخت کیبورد پایین صفحه (Reply Keyboard) با تنظیم سایز و رنگ."""

    def __init__(self, resize: bool = True):
        self._buttons = []
        self.resize = resize

    def button(self, text: str, style: str | None = None):
        """دکمه متنی با رنگ اختیاری (primary, success, danger)."""
        btn = {"text": text}
        if style:
            btn["style"] = style
        return btn

    def row(self, *buttons):
        self._buttons.append(list(buttons))
        return self

    def build(self) -> dict:
        return {
            "keyboard": self._buttons,
            "resize_keyboard": self.resize,  # سایز ۸۰
            "one_time_keyboard": False
        }
