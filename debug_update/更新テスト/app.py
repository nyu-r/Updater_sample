import sys
from pathlib import Path
import tkinter as tk
from tkinter import messagebox


ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from debug_update.update_support import (  # noqa: E402
    compare_versions,
    load_manifest,
    resolve_update_source,
    spawn_source_replacer,
)


APP_NAME = "社内ツール"
APP_VERSION = "1.0.0"
MANIFEST_FILE = Path(__file__).with_name("update_manifest.json")


class UpdateDemoApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(f"{APP_NAME} - ver {APP_VERSION}")
        self.geometry("560x340")
        self.minsize(500, 300)
        self.configure(bg="#f4f6f8")

        self._build_menu()
        self._build_body()

    def _build_menu(self) -> None:
        menubar = tk.Menu(self)
        update_menu = tk.Menu(menubar, tearoff=0)
        update_menu.add_command(label="更新を確認", command=self.check_update)
        update_menu.add_command(label="更新を実行", command=self.run_update)
        update_menu.add_separator()
        update_menu.add_command(label="終了", command=self.destroy)
        menubar.add_cascade(label="メニュー", menu=update_menu)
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
            text="更新前の版",
            font=("Segoe UI", 12, "bold"),
            bg="#fee2e2",
            fg="#991b1b",
            padx=12,
            pady=4,
        )
        badge.pack(pady=(0, 18))

        info = tk.Label(
            card,
            text=(
                "このフォルダは更新シミュレーション用です。\n"
                "デバッグフォルダ内の 更新テスト を起動して、その場で更新できます。"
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
        status.pack(pady=(0, 10))

        self.path_var = tk.StringVar(value=f"実行ファイル: {Path(__file__).resolve()}")
        path_label = tk.Label(
            card,
            textvariable=self.path_var,
            font=("Segoe UI", 9),
            bg="white",
            fg="#6b7280",
            wraplength=460,
            justify="center",
        )
        path_label.pack(pady=(0, 16))

        update_button = tk.Button(
            card,
            text="更新して再起動",
            command=self.run_update,
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            padx=18,
            pady=8,
        )
        update_button.pack()

    def _read_manifest(self) -> dict:
        return load_manifest(MANIFEST_FILE)

    def check_update(self) -> None:
        manifest = self._read_manifest()
        latest_version = manifest.get("latest_version")

        if not latest_version:
            messagebox.showwarning("更新確認", "更新情報を読み込めませんでした。")
            return

        comparison = compare_versions(APP_VERSION, latest_version)
        release_notes = manifest.get("release_notes", "")
        source = resolve_update_source(MANIFEST_FILE, manifest)

        if comparison < 0:
            self.status_var.set(f"最新版 {latest_version} が利用可能です。")
            messagebox.showinfo(
                "更新確認",
                f"現在のバージョン: {APP_VERSION}\n"
                f"最新版: {latest_version}\n"
                f"更新元: {source}\n\n"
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

    def run_update(self) -> None:
        manifest = self._read_manifest()
        latest_version = manifest.get("latest_version")

        if not latest_version:
            messagebox.showwarning("更新", "更新情報を読み込めませんでした。")
            return

        if compare_versions(APP_VERSION, latest_version) >= 0:
            messagebox.showinfo("更新", "すでに最新です。")
            return

        source = resolve_update_source(MANIFEST_FILE, manifest)
        release_notes = manifest.get("release_notes", "")

        if not source.exists():
            messagebox.showerror("更新", f"更新元が見つかりません:\n{source}")
            return

        confirmed = messagebox.askyesno(
            "更新確認",
            f"ver {latest_version} に更新しますか？\n\n"
            f"更新元: {source}\n\n"
            f"{release_notes}",
        )
        if not confirmed:
            return

        self.status_var.set("更新処理を開始しました。再起動を待っています。")
        self.update_idletasks()

        restart_argv = [sys.executable, str(Path(__file__).resolve())]
        spawn_source_replacer(source, Path(__file__).resolve(), restart_argv)
        self.after(200, self.destroy)


if __name__ == "__main__":
    UpdateDemoApp().mainloop()
