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
        # pypdfがない場合の代替: PyPDF2を試す
        try:
            from PyPDF2 import PdfReader, PdfWriter
        except ImportError:
            os.system(f'osascript -e \'display dialog "pypdfライブラリがインストールされていません。\\n\\nターミナルで以下を実行してください:\\npip3 install pypdf" buttons {{"OK"}} default button 1 with icon stop\'')
            return False
    
    input_file = Path(input_path)
    
    if not input_file.exists():
        os.system(f'osascript -e \'display dialog "ファイルが見つかりません: {input_path}" buttons {{"OK"}} default button 1 with icon stop\'')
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
        os.system(f'osascript -e \'display dialog "エラーが発生しました: {error_msg}" buttons {{"OK"}} default button 1 with icon stop\'')
        return False


def main():
    """コマンドライン実行用のメイン関数"""
    if len(sys.argv) < 2:
        print("使い方: python pdf_splitter.py <PDFファイルのパス>")
        print("\n例:")
        print("  python pdf_splitter.py document.pdf")
        sys.exit(1)
    
    for pdf_file in sys.argv[1:]:
        if os.path.exists(pdf_file):
            split_pdf(pdf_file)


if __name__ == "__main__":
    main()



