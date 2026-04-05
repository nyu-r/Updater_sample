import sys
from pathlib import Path
import tkinter as tk
from tkinter import messagebox


PACKAGE_DIR = Path(__file__).resolve().parent
ROOT_DIR = PACKAGE_DIR.parents[4]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from debug_update.update_support import compare_versions, load_manifest  # noqa: E402


APP_NAME = "社内ツール"
APP_VERSION = "1.1.0"
MANIFEST_FILE = ROOT_DIR / "shared_manifest" / "update_manifest.json"


class UpdateDemoApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(f"{APP_NAME} - ver {APP_VERSION}")
        self.geometry("520x320")
        self.minsize(480, 280)
        self.configure(bg="#eef8f1")

        self._build_menu()
        self._build_body()

    def _build_menu(self) -> None:
        menubar = tk.Menu(self)
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="更新を確認", command=self.check_update)
        help_menu.add_separator()
        help_menu.add_command(label="終了", command=self.destroy)
        menubar.add_cascade(label="メニュー", menu=help_menu)
        self.config(menu=menubar)

    def _build_body(self) -> None:
        card = tk.Frame(self, bg="white", bd=1, relief="solid")
        card.pack(fill="both", expand=True, padx=24, pady=24)

        title = tk.Label(
            card,
            text=f"{APP_NAME} ver {APP_VERSION}",
            font=("Segoe UI", 18, "bold"),
            bg="white",
            fg="#1f2937",
        )
        title.pack(pady=(24, 8))

        badge = tk.Label(
            card,
            text="ZIP配布物",
            font=("Segoe UI", 12, "bold"),
            bg="#dcfce7",
            fg="#166534",
            padx=12,
            pady=4,
        )
        badge.pack(pady=(0, 18))

        info = tk.Label(
            card,
            text=(
                "このフォルダは ZIP を展開した配布物を模した構成です。\n"
                "app.py と補助ファイルが同じルートにまとまっています。"
            ),
            font=("Segoe UI", 11),
            bg="white",
            fg="#374151",
            justify="center",
        )
        info.pack(pady=(0, 10))

        self.status_var = tk.StringVar(value="更新確認前です。")
        status = tk.Label(
            card,
            textvariable=self.status_var,
            font=("Segoe UI", 10),
            bg="white",
            fg="#6b7280",
        )
        status.pack(pady=(0, 18))

    def check_update(self) -> None:
        manifest = load_manifest(MANIFEST_FILE)
        latest_version = manifest.get("latest_version")

        if not latest_version:
            messagebox.showwarning("更新確認", "更新情報を読み込めませんでした。")
            return

        comparison = compare_versions(APP_VERSION, latest_version)
        release_notes = manifest.get("release_notes", "")

        if comparison < 0:
            self.status_var.set(f"最新版 {latest_version} が利用可能です。")
            messagebox.showinfo(
                "更新確認",
                f"現在のバージョン: {APP_VERSION}\n"
                f"最新版: {latest_version}\n\n"
                f"更新が必要です。\n{release_notes}",
            )
        elif comparison == 0:
            self.status_var.set("最新バージョンです。")
            messagebox.showinfo(
                "更新確認",
                f"現在のバージョン: {APP_VERSION}\n"
                f"最新版: {latest_version}\n\n"
                "すでに最新です。",
            )
        else:
            self.status_var.set("ローカル版が最新版より新しいです。")
            messagebox.showinfo(
                "更新確認",
                f"現在のバージョン: {APP_VERSION}\n"
                f"最新版: {latest_version}\n\n"
                "ローカル版のほうが新しいです。",
            )


if __name__ == "__main__":
    UpdateDemoApp().mainloop()
