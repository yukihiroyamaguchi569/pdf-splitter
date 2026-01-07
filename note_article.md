# 【Mac】PDFを1ページごとに分割する便利ツールを作ってみた

## はじめに

こんにちは、ヤマグチです！NOTEから今年のまとめが来て、今年は1本もNOTEを書いていないことに気づきました。さすがに0は寂しいので、急いで1本書きました！

「複数ページのPDFから特定のページだけを取り出したい」「1ページずつ別々のファイルにしたい」そんな経験、ありませんか？Adobe Acrobatなどの有料ソフトを使えば簡単にできますが、もっと手軽に、しかも無料でできる方法があります！

今回はMacの「Automator」という標準アプリを使って、**右クリックだけでPDFを分割できるツール**を作ってみました。

## 完成形のイメージ

完成すると、こんな感じで使えるようになります：

1. PDFファイルを右クリック
2. 「クイックアクション」→「PDFを1ページごとに分割」を選択
3. 自動的にページごとのPDFファイルが生成される！

便利ですよね！それでは作り方を見ていきましょう。

## 必要なもの

- Mac（macOS）
- Python 3（Macに標準でインストールされています）
- 10分程度の時間

特別なソフトは必要ありません！

## 準備：必要なライブラリをインストール

まず、PDFを扱うためのPythonライブラリをインストールします。

### 1. ターミナルを開く

Spotlight（⌘ + Space）で「ターミナル」と検索して開きます。

### 2. 作業フォルダを作成

好きな場所に作業フォルダを作成します。ここでは例として「書類」フォルダに作成しますが、お好みの場所でOKです。

```bash
# 書類フォルダに作業フォルダを作成（例）
mkdir ~/Documents/PDF分解ツール
cd ~/Documents/PDF分解ツール

# もしくはデスクトップに作成する場合
# mkdir ~/Desktop/PDF分解ツール
# cd ~/Desktop/PDF分解ツール
```

**💡 ヒント**: `pwd`コマンドを実行すると、現在いるフォルダの絶対パスが表示されます。このパスを後で使うのでメモしておきましょう！

```bash
pwd
# 例: /Users/あなたの名前/Documents/PDF分解ツール
```

### 3. Python仮想環境を作成

```bash
# 仮想環境を作成
python3 -m venv venv

# 仮想環境をアクティベート
source venv/bin/activate
```

### 4. pypdfライブラリをインストール

```bash
pip install pypdf
```

これで準備完了です！

## PDF分割スクリプトを作成

次に、実際にPDFを分割するPythonスクリプトを作成します。

### pdf_splitter.py

テキストエディタ（メモ帳やVSCodeなど）で以下のファイルを作成し、`pdf_splitter.py`という名前で先ほどのフォルダに保存します。

```python
#!/usr/bin/env python3
"""
PDFファイルを1ページごとに分割するスクリプト
"""
import sys
import os
from pathlib import Path

def split_pdf(input_path):
    """PDFファイルを1ページごとに分割"""
    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError:
        os.system(f'osascript -e \'display dialog "pypdfライブラリがインストールされていません。" buttons {{"OK"}} default button 1 with icon stop\'')
        return False
  
    input_file = Path(input_path)
  
    if not input_file.exists():
        os.system(f'osascript -e \'display dialog "ファイルが見つかりません" buttons {{"OK"}} default button 1 with icon stop\'')
        return False
  
    if input_file.suffix.lower() != '.pdf':
        os.system(f'osascript -e \'display dialog "PDFファイルを選択してください" buttons {{"OK"}} default button 1 with icon stop\'')
        return False
  
    # 出力先ディレクトリ
    output_dir = input_file.parent / f"{input_file.stem}_pages"
    output_dir.mkdir(parents=True, exist_ok=True)
  
    try:
        reader = PdfReader(input_file)
        total_pages = len(reader.pages)
      
        # 各ページを保存
        for page_num in range(total_pages):
            writer = PdfWriter()
            writer.add_page(reader.pages[page_num])
          
            output_filename = output_dir / f"{input_file.stem}_page_{page_num + 1:03d}.pdf"
          
            with open(output_filename, 'wb') as output_file:
                writer.write(output_file)
      
        # 完了通知
        os.system(f'osascript -e \'display notification "{total_pages}ページを分割しました" with title "PDF分割完了" subtitle "{input_file.name}"\'')
      
        # Finderで出力フォルダを開く
        os.system(f'open "{output_dir}"')
      
        return True
      
    except Exception as e:
        error_msg = str(e).replace("'", "\\'").replace('"', '\\"')
        os.system(f'osascript -e \'display dialog "エラーが発生しました" buttons {{"OK"}} default button 1 with icon stop\'')
        return False


def main():
    """コマンドライン実行用のメイン関数"""
    if len(sys.argv) < 2:
        print("使い方: python pdf_splitter.py <PDFファイルのパス>")
        sys.exit(1)
  
    for pdf_file in sys.argv[1:]:
        if os.path.exists(pdf_file):
            split_pdf(pdf_file)


if __name__ == "__main__":
    main()
```

## Automator Quick Actionを設定

ここからが本番！MacのAutomatorで右クリックメニューに追加します。

### 1. Automatorを開く

Spotlight（⌘ + Space）で「Automator」と検索して開きます。

### 2. 新規作成

「ファイル」→「新規」を選択し、「**クイックアクション**」を選択して「選択」ボタンをクリック。

### 3. ワークフローの設定

画面上部の設定を以下のように変更します：

- **ワークフローが受け取る現在の項目**: **PDFファイル**
- **検索対象**: **Finder**
- **イメージ**: お好みのアイコン（PDFっぽいものがおすすめ）
- **カラー**: お好みの色

### 4. アクションを追加

左側の検索欄で「**シェルスクリプトを実行**」と検索し、見つかったら右側のワークフローエリアにドラッグ＆ドロップします。

### 5. シェルスクリプトの設定

追加されたアクションで以下のように設定します：

- **シェル**: `/bin/bash`
- **入力の引き渡し方法**: **引数として**

### 6. スクリプトを記述

テキストエリアに以下のスクリプトを貼り付けます：

```bash
for f in "$@"
do
    /Users/あなたの名前/Documents/PDF分解ツール/venv/bin/python3 /Users/あなたの名前/Documents/PDF分解ツール/pdf_splitter.py "$f"
done
```

**⚠️ 重要**: `あなたの名前`と `Documents`の部分は、**手順2でメモした絶対パス**に置き換えてください。

例えば、`pwd`コマンドで `/Users/tanaka/Documents/PDF分解ツール` と表示された場合：

```bash
for f in "$@"
do
    /Users/tanaka/Documents/PDF分解ツール/venv/bin/python3 /Users/tanaka/Documents/PDF分解ツール/pdf_splitter.py "$f"
done
```

デスクトップに作成した場合は `Desktop` に、書類フォルダに作成した場合は `Documents` になります。

### 7. 保存

⌘ + S（または「ファイル」→「保存」）で保存します。

名前は「**PDFを1ページごとに分割**」など、わかりやすい名前をつけましょう。

## 使い方

設定が完了したら、実際に使ってみましょう！

### 基本的な使い方

1. FinderでPDFファイルを右クリック（または2本指タップ）
2. 「クイックアクション」→「PDFを1ページごとに分割」を選択
3. 自動的に分割が開始されます
4. 完了すると通知が表示され、分割されたPDFが入ったフォルダが自動で開きます！

### 出力されるファイル

例えば、`document.pdf`という10ページのPDFを分割すると：

- 📁 `document_pages` フォルダが作成され、その中に：
  - `document_page_001.pdf`
  - `document_page_002.pdf`
  - `document_page_003.pdf`
  - ...
  - `document_page_010.pdf`

というファイルが生成されます。

### 複数ファイルの一括処理

複数のPDFファイルを選択して、同じ操作を実行すると、すべてのファイルを一度に分割できます！便利ですね。

## トラブルシューティング

### Quick Actionが表示されない場合

**システム設定を確認**

1. システム設定 → プライバシーとセキュリティ → 拡張機能 → Finder
2. Automatorが有効になっているか確認

### エラーが発生する場合

**パスの確認**

- Automatorのシェルスクリプト内のパスが正しいか確認してください
- ターミナルで作業フォルダに移動して、`pwd`コマンドで絶対パスを確認できます

**ライブラリの確認**

作業フォルダに移動してから確認します：

```bash
# 作業フォルダに移動（パスは自分の環境に合わせて変更）
cd ~/Documents/PDF分解ツール

# 仮想環境をアクティベート
source venv/bin/activate

# pypdfがインストールされているか確認
pip list | grep pypdf
```

pypdfがインストールされているか確認しましょう。

## まとめ

今回は、MacのAutomatorを使って、PDFを1ページごとに分割する便利なツールを作りました。

### このツールの良いところ

✅ 無料で使える
✅ Adobe Acrobatなどの有料ソフトが不要
✅ 右クリックだけで簡単に使える
✅ 複数ファイルの一括処理も可能
✅ 完了通知が来るので安心

一度設定してしまえば、何度でも使えます！

PDF操作でお困りの方の参考になれば嬉しいです。

## ソースコード

今回作成したツールのソースコードはGitHubで公開しています：

🔗 **GitHub**: https://github.com/yukihiroyamaguchi569/pdf-splitter

詳しい設定手順やREADMEもありますので、ぜひご覧ください！

---

最後まで読んでいただき、ありがとうございました！
もし役に立ったら、スキやフォローをいただけると嬉しいです 😊

## タグ

#Mac #PDF #Automator #Python #便利ツール #作業効率化
