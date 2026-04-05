# Update Demo Apps

`ver 1.0.0` と `ver 1.1.0` の差分確認用に作った tkinter アプリです。

## 起動

```powershell
cd debug_update\更新テスト
uv run python app.py
```

### 更新シミュレーション

```powershell
cd debug_update\更新テスト
.\run.ps1
```

## 更新の仕組み

- `debug_update/更新テスト/app.py` はメニューの「更新を実行」から `py` ファイルを差し替えます
- 更新元は [`debug_update/更新テスト/payload/v1_1_0/app.py`](./debug_update/更新テスト/payload/v1_1_0/app.py) です
- 更新処理は、デバッグフォルダ内の `app.py` を新しい `py` で置き換えて再起動します
- 更新に必要な共通処理は [`debug_update/update_support.py`](./debug_update/update_support.py) にまとめています
- `debug_update/更新テスト/update_manifest.json` を読むので、フォルダ内だけで更新シミュレーションできます
- `debug_update/更新テスト/update_manifest.json` の `update_source_file` を変えると、更新元を切り替えられます

### ZIP 風のデバッグ配布物

- [`debug_update/更新テスト/payload/v1_1_0/app.py`](./debug_update/更新テスト/payload/v1_1_0/app.py)
- [`debug_update/更新テスト/update_manifest.json`](./debug_update/更新テスト/update_manifest.json)
- [`debug_update/bk/更新テスト/app.py`](./debug_update/bk/更新テスト/app.py)
- [`debug_update/bk/更新テスト/payload/v1_1_0/app.py`](./debug_update/bk/更新テスト/payload/v1_1_0/app.py)
- [`debug_update/bk/更新テスト/update_manifest.json`](./debug_update/bk/更新テスト/update_manifest.json)
- [`debug_update/bk/restore.ps1`](./debug_update/bk/restore.ps1)
- [`debug_update/bk/README.txt`](./debug_update/bk/README.txt)

## 動作

- 画面上部とバッジでバージョン差を見えるようにしています
- メニューバーの「更新を確認」から最新版チェックができます
- `debug_update/更新テスト/app.py` には「更新を実行」メニューと「更新して再起動」ボタンがあります
- `debug_update/更新テスト/app.py` は `debug_update/更新テスト/payload/v1_1_0/app.py` を使って更新処理を起動します
- `debug_update/bk/更新テスト` を `debug_update/更新テスト` に上書きすると、元の状態に戻せます
- `debug_update/bk/restore.ps1` を実行すると、`bk` から `更新テスト` を復元できます
