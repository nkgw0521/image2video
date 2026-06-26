# img2video (Python / OpenCV版)

## 概要
BMP / PNG / JPG などの画像ファイルから動画（MP4）を生成するPythonスクリプトです。

## 主な機能
- 画像フォルダから動画生成
- ソート切替
  - ファイル名順（name）
  - 更新日時順（mtime）
  - 作成日時順（ctime）
- FPS（フレームレート）指定
- 解像度自動調整（リサイズ）

---

## 動作環境
- Python 3.8 以上
- OpenCV

---

## インストール

### pip使用
```bash
pip install opencv-python
```

### uv使用（推奨）
```bash
uv add opencv-python
```

---

## 使い方

### 基本
```bash
python img2video.py -i <画像フォルダ>
```

### 例
```bash
python img2video.py -i X:\images -o output.mp4 --sort mtime --fps 30
```

---

## オプション

| オプション | 説明 |
|-----------|------|
| -i, --input | 入力フォルダ（必須） |
| -o, --output | 出力動画（デフォルト: output.mp4） |
| --fps | フレームレート（デフォルト: 30） |
| --sort | ソート方法（name / mtime / ctime） |

---

## 注意事項

- 入力フォルダは**絶対パス推奨**
- Windowsでパス指定時は以下に注意

```bash
❌ .X:\path  (無効)
✅ X:\path
✅ "X:\path with space"
```

- 画像サイズが異なる場合、自動でリサイズされます

---

## よくあるエラー

### ModuleNotFoundError: cv2
→ 仮想環境のズレ

```bash
uv run python img2video.py
```

---

### FileNotFoundError
→ パス指定ミス

---

## サンプル構成
```
images/
  frame001.bmp
  frame002.bmp
  frame003.bmp
```

---

## ライセンス
MIT
