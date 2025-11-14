# -*- coding: utf-8 -*-
import threading
import time
import requests
import customtkinter as ctk
from tkinter import messagebox

# ==============================
# Config & constants
# ==============================
APP_TITLE = "DVMXH - AUTO SERVICE PRO ULTRA"
APP_SIZE = "860x640"

SERVICE_CONFIG = {
    "TikTok Follow": {
        "url": "https://like.vn/api/mua-follow-tiktok/order",
        "server_order": 6,
        "default_amount": 10,
        "referer": "https://like.vn/mua-follow-tiktok",
    },
    "TikTok Like": {
        "url": "https://like.vn/api/mua-like-tiktok/order",
        "server_order": 6,
        "default_amount": 10,
        "referer": "https://like.vn/mua-like-tiktok",
    },
    "TikTok View": {
        "url": "https://like.vn/api/mua-view-tiktok/order",
        "server_order": 4,
        "default_amount": 1000,
        "referer": "https://like.vn/mua-view-tiktok",
    },
    "Facebook Follow (Profile)": {
        "url": "https://like.vn/api/mua-follow-facebook/order",
        "server_order": 6,
        "default_amount": 10,
        "referer": "https://like.vn/mua-follow-facebook",
    },
    "Facebook Like (Fanpage)": {
        "url": "https://like.vn/api/mua-like-fanpage-facebook/order",
        "server_order": 7,
        "default_amount": 10,
        "referer": "https://like.vn/mua-like-fanpage-facebook",
    },
    "Facebook Follow (Fanpage)": {
        "url": "https://like.vn/api/mua-like-fanpage-facebook/order",
        "server_order": 6,
        "default_amount": 10,
        "referer": "https://like.vn/mua-like-fanpage-facebook",
    },
}

# ==============================
# Networking helpers
# ==============================
def build_headers(api_key: str, referer: str) -> dict:
    return {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
        ),
        "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
        "x-requested-with": "XMLHttpRequest",
        "Origin": "https://like.vn",
        "Referer": referer,
        "api-token": api_key,
        "Accept": "application/json, text/javascript, */*; q=0.01",
        "Accept-Encoding": "gzip, deflate, br",
        "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.6,en;q=0.5",
        "sec-ch-ua": '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin"
    }

def mua_dichvu(link: str, api_key: str, service_name: str, amount: int, server_order: int, note: str = "") -> dict:
    cfg = SERVICE_CONFIG[service_name]
    url = cfg["url"]
    headers = build_headers(api_key, cfg["referer"])

    data = {
        "objectId": link,
        "server_order": server_order,
        "free": 1,
        "giftcode": "",
        "amount": amount,
        "note": note or ""
    }

    try:
        res = requests.post(url, headers=headers, data=data, timeout=20)
        try:
            payload = res.json()
        except ValueError:
            payload = {"message": "Server nghẽn, vui lòng thử lại sau!", "status": False}
        return {
            "ok": res.ok,
            "status_code": res.status_code,
            "data": payload,
        }
    except requests.exceptions.RequestException as e:
        return {
            "ok": False,
            "status_code": None,
            "data": {"message": f"Lỗi kết nối: {e}", "status": False},
        }

# ==============================
# GUI components
# ==============================
class ProUltraApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry(APP_SIZE)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        self._build_layout()
        self._bind_events()

    # Layout
    def _build_layout(self):
        # Main grid
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Header
        header_frame = ctk.CTkFrame(self, corner_radius=12)
        header_frame.grid(row=0, column=0, sticky="ew", padx=16, pady=(16, 8))
        header_frame.grid_columnconfigure(0, weight=1)

        self.banner = ctk.CTkLabel(
            header_frame,
            text="✨ DVMXH - AUTO SERVICE PRO ULTRA ✨\nTikTok & Facebook Auto Service",
            font=("Segoe UI", 20, "bold"),
        )
        self.banner.grid(row=0, column=0, padx=12, pady=12)

        # Content frame
        content = ctk.CTkFrame(self, corner_radius=12)
        content.grid(row=1, column=0, sticky="nsew", padx=16, pady=(8, 16))
        content.grid_columnconfigure(0, weight=1)
        content.grid_columnconfigure(1, weight=1)
        content.grid_rowconfigure(0, weight=1)

        # Left panel: Inputs
        left = ctk.CTkFrame(content, corner_radius=12)
        left.grid(row=0, column=0, sticky="nsew", padx=(12, 6), pady=12)
        for r in range(10):
            left.grid_rowconfigure(r, weight=0)
        left.grid_rowconfigure(9, weight=1)
        left.grid_columnconfigure(0, weight=1)
        left.grid_columnconfigure(1, weight=1)

        self.service_label = ctk.CTkLabel(left, text="Chọn dịch vụ", font=("Segoe UI", 14, "bold"))
        self.service_label.grid(row=0, column=0, columnspan=2, sticky="w", padx=10, pady=(10, 0))

        self.service_menu = ctk.CTkOptionMenu(
            left,
            values=list(SERVICE_CONFIG.keys()),
            width=260
        )
        self.service_menu.set("TikTok Follow")
        self.service_menu.grid(row=1, column=0, columnspan=2, sticky="ew", padx=10, pady=6)

        self.link_entry = ctk.CTkEntry(left, placeholder_text="Nhập link của bạn (objectId)")
        self.link_entry.grid(row=2, column=0, columnspan=2, sticky="ew", padx=10, pady=6)

        self.api_entry = ctk.CTkEntry(left, placeholder_text="Nhập API Key (https://like.vn/docs/api)")
        self.api_entry.grid(row=3, column=0, columnspan=2, sticky="ew", padx=10, pady=6)

        # Amount & server
        self.amount_label = ctk.CTkLabel(left, text="Số lượng (amount)")
        self.amount_label.grid(row=4, column=0, sticky="w", padx=10, pady=(12, 0))

        self.amount_entry = ctk.CTkEntry(left, placeholder_text="Ví dụ: 10")
        self.amount_entry.grid(row=4, column=1, sticky="ew", padx=10, pady=(12, 0))
        self._set_default_amount()

        self.server_label = ctk.CTkLabel(left, text="Server order")
        self.server_label.grid(row=5, column=0, sticky="w", padx=10, pady=6)

        self.server_entry = ctk.CTkEntry(left, placeholder_text="Ví dụ: 6")
        self.server_entry.grid(row=5, column=1, sticky="ew", padx=10, pady=6)
        self._set_default_server()

        self.note_label = ctk.CTkLabel(left, text="Ghi chú (không bắt buộc)")
        self.note_label.grid(row=6, column=0, sticky="w", padx=10, pady=6)

        self.note_entry = ctk.CTkEntry(left, placeholder_text="Ghi chú đơn hàng...")
        self.note_entry.grid(row=6, column=1, sticky="ew", padx=10, pady=6)

        # Action buttons
        self.action_frame = ctk.CTkFrame(left, corner_radius=8)
        self.action_frame.grid(row=7, column=0, columnspan=2, sticky="ew", padx=10, pady=12)
        self.action_frame.grid_columnconfigure(0, weight=1)
        self.action_frame.grid_columnconfigure(1, weight=1)
        self.action_frame.grid_columnconfigure(2, weight=1)

        self.btn_order = ctk.CTkButton(self.action_frame, text="Đặt đơn", command=self._on_order_click)
        self.btn_order.grid(row=0, column=0, sticky="ew", padx=6, pady=8)

        self.btn_clear = ctk.CTkButton(self.action_frame, text="Xóa dữ liệu", command=self._clear_inputs)
        self.btn_clear.grid(row=0, column=1, sticky="ew", padx=6, pady=8)

        self.btn_quick_defaults = ctk.CTkButton(self.action_frame, text="Mặc định dịch vụ", command=self._apply_service_defaults)
        self.btn_quick_defaults.grid(row=0, column=2, sticky="ew", padx=6, pady=8)

        # Progress & countdown
        self.progress_label = ctk.CTkLabel(left, text="")
        self.progress_label.grid(row=8, column=0, columnspan=2, sticky="w", padx=10, pady=4)

        self.progress_bar = ctk.CTkProgressBar(left)
        self.progress_bar.grid(row=9, column=0, columnspan=2, sticky="ew", padx=10, pady=(4, 12))
        self.progress_bar.set(0)

        # Right panel: Output & logs
        right = ctk.CTkFrame(content, corner_radius=12)
        right.grid(row=0, column=1, sticky="nsew", padx=(6, 12), pady=12)
        right.grid_columnconfigure(0, weight=1)
        right.grid_rowconfigure(1, weight=1)

        self.output_title = ctk.CTkLabel(right, text="Kết quả & nhật ký", font=("Segoe UI", 14, "bold"))
        self.output_title.grid(row=0, column=0, sticky="w", padx=10, pady=(10, 0))

        self.output_text = ctk.CTkTextbox(right, height=420)
        self.output_text.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        self.countdown_label = ctk.CTkLabel(right, text="Chưa có đơn chạy.")
        self.countdown_label.grid(row=2, column=0, sticky="w", padx=10, pady=(0, 10))

        # Footer
        footer = ctk.CTkFrame(self, corner_radius=12)
        footer.grid(row=2, column=0, sticky="ew", padx=16, pady=(0, 16))
        footer.grid_columnconfigure(0, weight=1)
        self.footer_label = ctk.CTkLabel(
            footer,
            text="© DVMXH Pro Ultra — Giao diện CustomTkinter | Made for speed & clarity",
            font=("Segoe UI", 12)
        )
        self.footer_label.grid(row=0, column=0, padx=12, pady=8)

    # Events
    def _bind_events(self):
        self.service_menu.configure(command=lambda _: self._apply_service_defaults())

    # Helpers
    def _log(self, text: str):
        self.output_text.insert("end", f"{text}\n")
        self.output_text.see("end")

    def _clear_inputs(self):
        self.link_entry.delete(0, "end")
        self.api_entry.delete(0, "end")
        self.amount_entry.delete(0, "end")
        self.server_entry.delete(0, "end")
        self.note_entry.delete(0, "end")
        self.progress_bar.set(0)
        self.progress_label.configure(text="")
        self.countdown_label.configure(text="Chưa có đơn chạy.")
        self._log("Đã xóa dữ liệu nhập.")

    def _set_default_amount(self):
        service = self.service_menu.get()
        default_amount = SERVICE_CONFIG[service]["default_amount"]
        self.amount_entry.delete(0, "end")
        self.amount_entry.insert(0, str(default_amount))

    def _set_default_server(self):
        service = self.service_menu.get()
        default_server = SERVICE_CONFIG[service]["server_order"]
        self.server_entry.delete(0, "end")
        self.server_entry.insert(0, str(default_server))

    def _apply_service_defaults(self):
        self._set_default_amount()
        self._set_default_server()
        self._log(f"Áp dụng mặc định cho dịch vụ: {self.service_menu.get()}")

    def _validate_inputs(self):
        link = self.link_entry.get().strip()
        api_key = self.api_entry.get().strip()
        service_name = self.service_menu.get()
        amount_str = self.amount_entry.get().strip()
        server_str = self.server_entry.get().strip()
        note = self.note_entry.get().strip()

        if not link:
            messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập link (objectId).")
            return None
        if not api_key:
            messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập API Key.")
            return None
        try:
            amount = int(amount_str)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Sai định dạng", "Số lượng (amount) phải là số nguyên dương.")
            return None
        try:
            server_order = int(server_str)
            if server_order <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Sai định dạng", "Server order phải là số nguyên dương.")
            return None

        return {
            "link": link,
            "api_key": api_key,
            "service_name": service_name,
            "amount": amount,
            "server_order": server_order,
            "note": note
        }

    def _on_order_click(self):
        params = self._validate_inputs()
        if not params:
            return

        # Disable button during run
        self.btn_order.configure(state="disabled")
        self.progress_label.configure(text="Đang xử lý đơn hàng...")
        self.progress_bar.set(0)
        self._log(f"→ Bắt đầu đặt đơn: {params['service_name']} | amount={params['amount']} | server={params['server_order']}")

        # Run in thread
        t = threading.Thread(target=self._run_order_thread, args=(params,))
        t.daemon = True
        t.start()

    def _run_order_thread(self, params):
        try:
            # Simulate staged progress while doing request
            self._set_progress(0.15, "Khởi tạo yêu cầu...")
            time.sleep(0.3)
            self._set_progress(0.35, "Liên hệ máy chủ...")
            result = mua_dichvu(
                link=params["link"],
                api_key=params["api_key"],
                service_name=params["service_name"],
                amount=params["amount"],
                server_order=params["server_order"],
                note=params["note"]
            )
            self._set_progress(0.65, "Nhận phản hồi máy chủ...")
            time.sleep(0.2)

            msg = result["data"].get("message", "Không có thông báo từ server.")
            status_code = result["status_code"]
            ok = result["ok"]

            if ok:
                self._set_progress(0.85, "Hoàn tất đơn hàng.")
                self._log(f"[OK {status_code}] {msg}")
                self.progress_label.configure(text="Đặt đơn thành công.")
            else:
                self._set_progress(0.85, "Hoàn tất với lỗi.")
                self._log(f"[ERR {status_code}] {msg}")
                self.progress_label.configure(text="Đặt đơn thất bại. Vui lòng kiểm tra thông tin.")
            self._set_progress(1.0, "Xong.")

            # Countdown block
            self._start_countdown(180, base_msg=msg)

        except Exception as e:
            self._log(f"Lỗi không mong muốn: {e}")
            self.progress_label.configure(text="Có lỗi xảy ra.")
        finally:
            self.btn_order.configure(state="normal")

    def _set_progress(self, value: float, label: str):
        self.progress_bar.set(value)
        self.progress_label.configure(text=label)

    def _start_countdown(self, seconds: int, base_msg: str = ""):
        for i in range(seconds, 0, -1):
            self.countdown_label.configure(text=f"Kết quả: {base_msg}\nChờ {i}s để thử lại...")
            time.sleep(1)
        self.countdown_label.configure(text="Sẵn sàng cho lần tiếp theo!")

# ==============================
# Entry point
# ==============================
if __name__ == "__main__":
    app = ProUltraApp()
    app.mainloop()
