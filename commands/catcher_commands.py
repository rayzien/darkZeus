"""
catcher_commands.py — Autocatcher control commands (.dark, .cooldown, .stop, .resume) (No Emojis)
"""
from utils import resume_from_captcha


def handle_dark(bot, token, channel_id, state, update_state_func):
    prefix = state.get("prefix", ".")
    new_val = not state.get('catch_enabled', True)
    update_state_func(token, {"catch_enabled": new_val})
    status_str = "ENGAGED" if new_val else "HALTED / OFFLINE"
    lines = [
        f"Catcher Status: {status_str}",
        f"Action: State saved in config.txt",
        f"Usage Hint: Type {prefix}dark again to toggle ON/OFF."
    ]
    text_msg = (
        f"**Autocatcher Toggled!** Catcher is now **{status_str}**.\n"
        f"Usage: Type `{prefix}dark` anytime to toggle ON or OFF."
    )
    return lines, "Module Toggled", text_msg


def handle_cooldown(bot, token, channel_id, prefix):
    lines = [
        "Mode: INSTANT ON SPAWN",
        "Rate Limit Cooldown: 120 seconds",
        "Status: PROTECTION SYSTEM ACTIVE",
        f"Usage Hint: Use {prefix}dark to pause or resume catching."
    ]
    text_msg = (
        f"**Cooldown Status:** Instant spawn detection | 120s anti-ban protection active.\n"
        f"Usage: Type `{prefix}dark` to pause or resume catching."
    )
    return lines, "Failsafe Monitor", text_msg


def handle_stop(bot, token, channel_id, update_state_func, prefix):
    update_state_func(token, {"catch_enabled": False})
    lines = [
        "Catcher status: OFF",
        "Failsafe: ENGAGED",
        "System: EMERGENCY HALT COMPLETE",
        f"Usage Hint: Type {prefix}dark to re-enable catching."
    ]
    text_msg = (
        f"**EMERGENCY HALT!** Autocatcher disabled immediately.\n"
        f"Usage: Type `{prefix}dark` when ready to resume catching."
    )
    return lines, "Emergency Halt", text_msg


def handle_resume(bot, token, channel_id, state, args=None, update_state_func=None):
    """Clears persistent captcha lock and resumes catching (and prior spawner if active)."""
    prefix = (state or {}).get("prefix", ".") or "."
    sub = args[1].strip().lower() if args and len(args) > 1 else ""
    restore_spam = False if sub in ("catch", "catcher", "only") else True

    res = resume_from_captcha(restore_spam=restore_spam, restore_catch=True)
    if update_state_func:
        try:
            update_state_func(token, {"catch_enabled": True})
        except Exception:
            pass

    catch_label = "ONLINE" if res["catch_enabled"] else "OFFLINE"
    spam_label = "RESTORED (ONLINE)" if res["restored_spam"] else ("ONLINE" if res["spam_enabled"] else "STANDBY")
    lines = [
        "Human Verification: CLEARED",
        f"Autocatcher: {catch_label}",
        f"Auto-Spawner: {spam_label}",
        "Supabase Sync: COMPLETE",
    ]
    text_msg = (
        f"> ### **DARK ZEUS — HUMAN VERIFIED & RESUMED**\n"
        f"> **Captcha Lock:** `CLEARED`  •  **Autocatcher:** `{catch_label}`  •  **Spawner:** `{spam_label}`\n"
        f"> **Tip:** Type `{prefix}status` to inspect live metrics or `{prefix}dashboard` for the Web UI."
    )
    return lines, "Human Verification Cleared", text_msg
