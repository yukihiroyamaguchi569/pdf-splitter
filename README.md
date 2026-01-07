# PDF分解ツール

PDFファイルを1ページごとに分割するツールです。

## セットアップ完了 ✅

- ✅ Python仮想環境（venv）を作成
- ✅ pypdfライブラリをインストール
- ✅ pdf_splitter.pyスクリプトを作成

## Automator Quick Actionの設定方法

### 手順

1. **Automatorを開く**
   - Launchpadから「Automator」を起動
   - または Spotlight（⌘+Space）で「Automator」と検索

2. **新規作成**
   - 「ファイル」→「新規」を選択
   - 「クイックアクション」を選択して「選択」ボタンをクリック

3. **ワークフローの設定**
   - 上部の設定を以下のように変更：
     - 「ワークフローが受け取る現在の項目」→ **PDFファイル**
     - 「検索対象」→ **Finder**
     - 「イメージ」→ お好みのアイコン（PDF関連がおすすめ）
     - 「カラー」→ お好みの色

4. **アクションを追加**
   - 左側の検索欄で「**シェルスクリプトを実行**」を検索
   - 「シェルスクリプトを実行」をダブルクリックまたは右側のワークフローエリアにドラッグ

5. **シェルスクリプトの設定**
   - 「シェル」のドロップダウンから **`/bin/bash`** を選択
   - 「入力の引き渡し方法」→ **引数として** を選択

6. **以下のスクリプトをコピー＆ペースト**

```bash
for f in "$@"
do
    /Users/Yukis_MacBook/Documents/Cursor/PDF分解ツール/venv/bin/python3 /Users/Yukis_MacBook/Documents/Cursor/PDF分解ツール/pdf_splitter.py "$f"
done
```

7. **保存**
   - ⌘+S または「ファイル」→「保存」
   - 名前：**「PDFを1ページごとに分割」**（お好みの名前でOK）
   - 保存をクリック

## 使い方

### Quick Actionとして使う

1. FinderでPDFファイルを右クリック（または2本指タップ）
2. 「クイックアクション」→「PDFを1ページごとに分割」を選択
3. 自動的に分割が開始されます
4. 完了すると通知が表示され、分割されたPDFが入ったフォルダが自動で開きます

### 複数ファイルの一括処理

複数のPDFファイルを選択して、同じ操作を実行すると、すべてのファイルを一度に分割できます！

### コマンドラインから使う（開発用）

```bash
# 仮想環境をアクティベート
source venv/bin/activate

# PDFファイルを分割
python pdf_splitter.py sample.pdf
```

## 出力形式

- 元のファイル名が `document.pdf` の場合：
  - 出力フォルダ: `document_pages`
  - 出力ファイル: 
    - `document_page_001.pdf`
    - `document_page_002.pdf`
    - `document_page_003.pdf`
    - ...

## 機能

- ✅ 1つのPDFを1ページごとに分割
- ✅ 自動的に出力フォルダを作成
- ✅ ファイル名にゼロパディング（001, 002, ...）
- ✅ 完了通知（macOS通知センター）
- ✅ 自動的にFinderで結果を表示
- ✅ エラーダイアログ表示
- ✅ 複数ファイルの一括処理対応

## トラブルシューティング

### Quick Actionが表示されない場合

1. **システム設定を確認**
   - システム設定 → プライバシーとセキュリティ → 拡張機能 → Finder
   - Automatorが有効になっているか確認

2. **Quick Actionを再インストール**
   - `~/Library/Services/` フォルダで作成したQuick Actionを削除
   - Automatorで再度作成

### エラーが発生する場合

- Pythonのパスが正しいか確認
- pypdfライブラリがインストールされているか確認：
  ```bash
  source venv/bin/activate
  pip list | grep pypdf
  ```

## ライセンス

個人利用・商用利用ともに自由に使用できます。



