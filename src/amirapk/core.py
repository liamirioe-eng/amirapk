"""هسته‌ی ارتباط با API بله."""

from __future__ import annotations

import os
from typing import Any

import httpx

from .exceptions import APIError

BASE_URL = "https://tapi.bale.ai/bot{token}"


class Client:
    """کلاینت ساده و کامل برای ارتباط با Bot API بله."""

    def __init__(self, token: str, timeout: float = 30.0):
        self._token = token
        self._base = BASE_URL.format(token=token)
        self._http = httpx.Client(timeout=timeout)
        self._self = self  # ارجاع به خود کلاینت

    def _call(self, method: str, **params: Any) -> Any:
        """ارسال درخواست به API بله."""
        params = {k: v for k, v in params.items() if v is not None}
        files = {}
        data = {}
        for key, value in params.items():
            if isinstance(value, str) and os.path.isfile(value):
                files[key] = open(value, "rb")
            else:
                data[key] = value

        if files:
            resp = self._http.post(f"{self._base}/{method}", data=data, files=files)
            for f in files.values():
                f.close()
        else:
            resp = self._http.post(f"{self._base}/{method}", json=data)

        result = resp.json()
        if not result.get("ok"):
            raise APIError(result.get("error_code", resp.status_code), result.get("description", "Unknown error"))
        return result.get("result")

    # ==========================================
    # ۱. اطلاعات ربات و وبهوک
    # ==========================================
    def get_me(self) -> dict:
        return self._call("getMe")

    def get_updates(self, offset: int | None = None, limit: int | None = None, timeout: int | None = None) -> list:
        return self._call("getUpdates", offset=offset, limit=limit, timeout=timeout)

    def set_webhook(self, url: str, certificate: str | None = None) -> bool:
        return self._call("setWebhook", url=url, certificate=certificate)

    def delete_webhook(self) -> bool:
        return self._call("deleteWebhook")

    def get_webhook_info(self) -> dict:
        return self._call("getWebhookInfo")

    # ==========================================
    # ۲. ارسال پیام‌ها و فایل‌ها
    # ==========================================
    def send_message(self, chat_id: int | str, text: str, reply_markup: dict | None = None, reply_to_message_id: int | None = None, parse_mode: str | None = None, message_thread_id: int | None = None) -> dict:
        return self._call("sendMessage", chat_id=chat_id, text=text, reply_markup=reply_markup, reply_to_message_id=reply_to_message_id, parse_mode=parse_mode, message_thread_id=message_thread_id)

    def send_photo(self, chat_id: int | str, photo: str, caption: str | None = None, reply_markup: dict | None = None, message_thread_id: int | None = None) -> dict:
        return self._call("sendPhoto", chat_id=chat_id, photo=photo, caption=caption, reply_markup=reply_markup, message_thread_id=message_thread_id)

    def send_audio(self, chat_id: int | str, audio: str, caption: str | None = None) -> dict:
        return self._call("sendAudio", chat_id=chat_id, audio=audio, caption=caption)

    def send_document(self, chat_id: int | str, document: str, caption: str | None = None, message_thread_id: int | None = None) -> dict:
        return self._call("sendDocument", chat_id=chat_id, document=document, caption=caption, message_thread_id=message_thread_id)

    def send_video(self, chat_id: int | str, video: str, caption: str | None = None) -> dict:
        return self._call("sendVideo", chat_id=chat_id, video=video, caption=caption)

    def send_voice(self, chat_id: int | str, voice: str, caption: str | None = None) -> dict:
        return self._call("sendVoice", chat_id=chat_id, voice=voice, caption=caption)

    def send_sticker(self, chat_id: int | str, sticker: str) -> dict:
        return self._call("sendSticker", chat_id=chat_id, sticker=sticker)

    def send_location(self, chat_id: int | str, latitude: float, longitude: float) -> dict:
        return self._call("sendLocation", chat_id=chat_id, latitude=latitude, longitude=longitude)

    def send_contact(self, chat_id: int | str, phone_number: str, first_name: str) -> dict:
        return self._call("sendContact", chat_id=chat_id, phone_number=phone_number, first_name=first_name)
        
    def send_media_group(self, chat_id: int | str, media: list) -> list:
        """ارسال آلبوم (گروهی از عکس‌ها یا ویدیوها)."""
        return self._call("sendMediaGroup", chat_id=chat_id, media=media)

    # ==========================================
    # ۳. مدیریت پیام‌ها
    # ==========================================
    def edit_message_text(self, chat_id: int | str, message_id: int, text: str, reply_markup: dict | None = None) -> dict:
        return self._call("editMessageText", chat_id=chat_id, message_id=message_id, text=text, reply_markup=reply_markup)

    def edit_message_caption(self, chat_id: int | str, message_id: int, caption: str) -> dict:
        return self._call("editMessageCaption", chat_id=chat_id, message_id=message_id, caption=caption)

    def delete_message(self, chat_id: int | str, message_id: int) -> bool:
        return self._call("deleteMessage", chat_id=chat_id, message_id=message_id)

    def forward_message(self, chat_id: int | str, from_chat_id: int | str, message_id: int) -> dict:
        return self._call("forwardMessage", chat_id=chat_id, from_chat_id=from_chat_id, message_id=message_id)
        
    def copy_message(self, chat_id: int | str, from_chat_id: int | str, message_id: int) -> dict:
        return self._call("copyMessage", chat_id=chat_id, from_chat_id=from_chat_id, message_id=message_id)

    def answer_callback_query(self, callback_query_id: str, text: str | None = None, show_alert: bool = False) -> bool:
        return self._call("answerCallbackQuery", callback_query_id=callback_query_id, text=text, show_alert=show_alert)

    # ==========================================
    # ۴. مدیریت چت و گروه
    # ==========================================
    def get_chat(self, chat_id: int | str) -> dict:
        return self._call("getChat", chat_id=chat_id)

    def leave_chat(self, chat_id: int | str) -> bool:
        return self._call("leaveChat", chat_id=chat_id)

    def get_chat_administrators(self, chat_id: int | str) -> list:
        return self._call("getChatAdministrators", chat_id=chat_id)

    def get_chat_members_count(self, chat_id: int | str) -> int:
        return self._call("getChatMembersCount", chat_id=chat_id)

    def get_chat_member(self, chat_id: int | str, user_id: int) -> dict:
        return self._call("getChatMember", chat_id=chat_id, user_id=user_id)

    def set_chat_photo(self, chat_id: int | str, photo: str) -> bool:
        return self._call("setChatPhoto", chat_id=chat_id, photo=photo)

    def delete_chat_photo(self, chat_id: int | str) -> bool:
        return self._call("deleteChatPhoto", chat_id=chat_id)

    def set_chat_title(self, chat_id: int | str, title: str) -> bool:
        return self._call("setChatTitle", chat_id=chat_id, title=title)

    def set_chat_description(self, chat_id: int | str, description: str) -> bool:
        return self._call("setChatDescription", chat_id=chat_id, description=description)

    def pin_chat_message(self, chat_id: int | str, message_id: int) -> bool:
        return self._call("pinChatMessage", chat_id=chat_id, message_id=message_id)

    def unpin_chat_message(self, chat_id: int | str) -> bool:
        return self._call("unpinChatMessage", chat_id=chat_id)

    # ==========================================
    # ۵. مدیریت اعضا
    # ==========================================
    def kick_chat_member(self, chat_id: int | str, user_id: int) -> bool:
        return self._call("kickChatMember", chat_id=chat_id, user_id=user_id)

    def unban_chat_member(self, chat_id: int | str, user_id: int) -> bool:
        return self._call("unbanChatMember", chat_id=chat_id, user_id=user_id)

    def restrict_chat_member(self, chat_id: int | str, user_id: int, permissions: dict) -> bool:
        return self._call("restrictChatMember", chat_id=chat_id, user_id=user_id, permissions=permissions)

    def promote_chat_member(self, chat_id: int | str, user_id: int) -> bool:
        return self._call("promoteChatMember", chat_id=chat_id, user_id=user_id)

    def set_chat_administrator_custom_title(self, chat_id: int | str, user_id: int, custom_title: str) -> bool:
        return self._call("setChatAdministratorCustomTitle", chat_id=chat_id, user_id=user_id, custom_title=custom_title)

    # ==========================================
    # ۶. پرداخت و فروشگاه
    # ==========================================
    def send_invoice(self, chat_id: int | str, title: str, description: str, payload: str, provider_token: str, currency: str, prices: list) -> dict:
        """ارسال فاکتور برای پرداخت."""
        return self._call("sendInvoice", chat_id=chat_id, title=title, description=description, payload=payload, provider_token=provider_token, currency=currency, prices=prices)

    def answer_pre_checkout_query(self, pre_checkout_query_id: str, ok: bool, error_message: str | None = None) -> bool:
        """پاسخ به پیش‌فاکتور پرداخت."""
        return self._call("answerPreCheckoutQuery", pre_checkout_query_id=pre_checkout_query_id, ok=ok, error_message=error_message)

    # ==========================================
    # ۷. متدهای جانبی
    # ==========================================
    def get_file(self, file_id: str) -> dict:
        return self._call("getFile", file_id=file_id)

    def set_my_commands(self, commands: list) -> bool:
        return self._call("setMyCommands", commands=commands)

    def get_my_commands(self) -> list:
        return self._call("getMyCommands")

    def send_chat_action(self, chat_id: int | str, action: str) -> bool:
        return self._call("sendChatAction", chat_id=chat_id, action=action)

    # ==========================================
    # ۸. بستن کلاینت
    # ==========================================

    def send_animation(self, chat_id: int | str, animation: str, caption: str | None = None) -> dict:
        return self._call("sendAnimation", chat_id=chat_id, animation=animation, caption=caption)

    def edit_message_reply_markup(self, chat_id: int | str, message_id: int, reply_markup: dict | None = None) -> dict:
        return self._call("editMessageReplyMarkup", chat_id=chat_id, message_id=message_id, reply_markup=reply_markup)

    def create_chat_invite_link(self, chat_id: int | str) -> dict:
        return self._call("createChatInviteLink", chat_id=chat_id)

    def revoke_chat_invite_link(self, chat_id: int | str, invite_link: str) -> dict:
        return self._call("revokeChatInviteLink", chat_id=chat_id, invite_link=invite_link)

    def export_chat_invite_link(self, chat_id: int | str) -> str:
        return self._call("exportChatInviteLink", chat_id=chat_id)

    def ban_chat_member(self, chat_id: int | str, user_id: int) -> bool:
        return self._call("banChatMember", chat_id=chat_id, user_id=user_id)

    def unban_chat_member(self, chat_id: int | str, user_id: int) -> bool:
        return self._call("unbanChatMember", chat_id=chat_id, user_id=user_id)

    def unpin_all_chat_messages(self, chat_id: int | str) -> bool:
        return self._call("unpinAllChatMessages", chat_id=chat_id)

    def upload_sticker_file(self, user_id: int, png_sticker: str) -> dict:
        return self._call("uploadStickerFile", user_id=user_id, png_sticker=png_sticker)

    def create_new_sticker_set(self, user_id: int, name: str, title: str, png_sticker: str, emojis: str) -> bool:
        return self._call("createNewStickerSet", user_id=user_id, name=name, title=title, png_sticker=png_sticker, emojis=emojis)

    def add_sticker_to_set(self, user_id: int, name: str, png_sticker: str, emojis: str) -> bool:
        return self._call("addStickerToSet", user_id=user_id, name=name, png_sticker=png_sticker, emojis=emojis)

    def ask_review(self, chat_id: int | str) -> dict:
        return self._call("askReview", chat_id=chat_id)

    def inquire_transaction(self, transaction_id: str) -> dict:
        return self._call("inquireTransaction", transaction_id=transaction_id)

    def create_invoice_link(self, title: str, description: str, payload: str, provider_token: str, prices: list) -> str:
        return self._call("createInvoiceLink", title=title, description=description, payload=payload, provider_token=provider_token, prices=prices)


    # ===== متدهای مدیریت منو و وضعیت =====
    def set_my_commands(self, commands: list) -> bool:
        """تنظیم منوی دستورات ربات."""
        return self._call("setMyCommands", commands=commands)

    def get_my_commands(self) -> list:
        """دریافت منوی دستورات ربات."""
        return self._call("getMyCommands")

    def send_chat_action(self, chat_id: int | str, action: str) -> bool:
        """نمایش وضعیت (مثلاً typing یا upload_photo)."""
        return self._call("sendChatAction", chat_id=chat_id, action=action)

    # ===== متدهای دانلود فایل =====
    def download_file(self, file_id: str, save_path: str) -> str:
        """دانلود فیزیکی فایل با استفاده از file_id."""
        file_info = self.get_file(file_id)
        file_path = file_info.get("file_path")
        if not file_path:
            raise Exception("مسیر فایل پیدا نشد.")
        
        url = f"https://tapi.bale.ai/file/bot{self._token}/{file_path}"
        resp = self._http.get(url)
        with open(save_path, "wb") as f:
            f.write(resp.content)
        return save_path

    # ===== متدهای تاپیک (Forum Topics) =====
    def create_forum_topic(self, chat_id: int | str, name: str) -> dict:
        """ساخت تاپیک جدید در گروه."""
        return self._call("createForumTopic", chat_id=chat_id, name=name)

    def edit_forum_topic(self, chat_id: int | str, message_thread_id: int, name: str) -> bool:
        """ویرایش نام تاپیک."""
        return self._call("editForumTopic", chat_id=chat_id, message_thread_id=message_thread_id, name=name)

    def delete_forum_topic(self, chat_id: int | str, message_thread_id: int) -> bool:
        """حذف تاپیک."""
        return self._call("deleteForumTopic", chat_id=chat_id, message_thread_id=message_thread_id)


    # ===== متدهای جدید Bot API بله =====
    def set_my_settings(self, settings: dict) -> bool:
        """تغییر تنظیمات ربات (از جمله عضویت در گروه‌ها)."""
        return self._call("setMySettings", settings=settings)

    def set_my_name(self, name: str) -> bool:
        """تغییر نام ربات."""
        return self._call("setMyName", name=name)

    def get_my_name(self) -> dict:
        """دریافت نام فعلی ربات."""
        return self._call("getMyName")

    def set_my_description(self, description: str) -> bool:
        """تغییر توضیحات/پیام خوش‌آمد ربات."""
        return self._call("setMyDescription", description=description)

    def get_my_description(self) -> dict:
        """دریافت توضیحات فعلی ربات."""
        return self._call("getMyDescription")

    def set_my_profile_photo(self, photo: str) -> bool:
        """تغییر عکس پروفایل ربات."""
        return self._call("setMyProfilePhoto", photo=photo)

    def remove_my_profile_photo(self) -> bool:
        """حذف عکس پروفایل ربات."""
        return self._call("removeMyProfilePhoto")


    @property
    def self(self) -> "Client":
        """ارجاع به خود کلاینت (برای دسترسی راحت در هندلرها)."""
        return self._self



    def get_user(self, user_id: int) -> dict:
        """دریافت اطلاعات یک کاربر با آیدی."""
        return self._call("getUser", user_id=user_id)

    def close(self):
        self._http.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
