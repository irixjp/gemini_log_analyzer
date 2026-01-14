# Gemini AI Log Analyzer

Ansible 等で収集した複数のサーバーのログや設定ファイルを、最新の Gemini AI (Google Gen AI SDK) を使用して横断的に解析し、障害の根本原因を特定するためのツールです。

## 特徴

- **マルチホスト相関分析**: サーバーごとに整理されたディレクトリ構造を AI が理解し、ホスト間の相関関係（例：DB停止によるアプリのエラーなど）を特定します。
- **最新モデル最適化**: 2026年現在の最新モデル（`gemini-2.5-flash` 等）に対応し、高速かつ精度の高い解析を実現します。
- **柔軟な解析指示**: 解析対象ディレクトリ内に `.instruction`（AIの役割）や `.prompt`（出力形式）を配置することで、障害状況に応じたカスタマイズが可能です。
- **uv による環境管理**: `uv` を使用した高速かつ再現可能な Python 環境構築に対応しています。

## ディレクトリ構造のルール

解析対象ディレクトリ（例：`samples/`）は、以下の構造にすることで AI がホスト名やファイルパスを正しく認識します。

```text
analysis_target/
├── .instruction          # (任意) AIの人格定義
├── .prompt               # (任意) 出力形式の指示
└── host1.example.com     # ホスト名ディレクトリ（複数ホストの情報を配置可能）
    ├── etc/              # サーバー内のパスを模した構造
    │   └── hosts        # 取得した設定ファイルなどを配置
    ├── journalctl_-p_err # コマンド実行結果をテキスト化したファイル
    └── ps_auxf           # 同上
```

## setup

``` shell
git clone 
uv sync
```

## usage

``` shell
export GEMINI_API_KEY='your_api_key_here'
uv run python log_analyzer.py samples/
```

自分のAPIキーで利用可能なモデルの一覧を確認
``` shell
uv run python list_models.py
```

## 運用上のヒント

Ansible でログを収集する際、fetch モジュールでディレクトリに集約し、その直後にこのスクリプトを自動実行するように Playbook を構成することで、障害発生から数分以内に AI によるレポートを Redmine や Slack へ投稿する仕組みを構築できます。
