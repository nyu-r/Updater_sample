# WinForms 更新サンプル

これは、以下の要素で動く最小構成の Windows Forms 更新サンプルです。

- ファイルサーバ上の manifest ファイル
- 別プロセスの `Updater.exe`
- シミュレーション用のローカルパッケージ

## プロジェクト構成

- `src/MyApp` - WinForms 本体
- `src/Updater` - 更新用 exe

## ビルド

```powershell
dotnet build .\WinFormsUpdateSample.sln
```

## 起動

ビルド後、次の exe を起動します。

```powershell
.\src\MyApp\bin\Debug\net10.0-windows\MyApp.exe
```

## サンプル manifest

アプリは次のファイルを読みます。

```text
sample-server\manifest.json
```

サンプルパッケージは次の場所にあります。

```text
sample-server\packages\1.1.0\package
```

## 動作の流れ

1. アプリが manifest を読み込みます。
2. `latestVersion` が現在の `app.version` より新しければ、更新確認を表示します。
3. アプリは `Updater.exe` を起動して終了します。
4. `Updater.exe` がパッケージディレクトリの内容をアプリディレクトリにコピーします。
5. アプリが再起動します。

## 補足

- このサンプルでは、バージョンファイル `app.version` を更新して、更新後の状態を再現しています。
- 後から `sample-server` のパスを UNC パスに差し替えることもできます。
