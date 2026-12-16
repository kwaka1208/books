---
title: "2-3 Python のインストール"
description: "Windows・WSL / Linux・macOSのそれぞれで、Pythonをインストールしてバージョンを確認する方法を解説します。"
sidebar:
  order: 203
---

## Windows (PowerShell)
1. [Python 公式サイト](https://www.python.org/downloads/windows/)からインストーラーをダウンロードします。
2. インストール時に **"Add Python to PATH"** に必ずチェックを入れてください。
3. インストール後、PowerShell で `python --version` を実行して確認します。

## Windows (WSL) / Linux (Ubuntu)
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv -y
```

## macOS
```bash
brew install python
```

## バージョン確認
環境により `python` または `python3` コマンドを使用します。

```bash
python3 --version
# または
python --version
```
