# CLAUDE.md

このリポジトリは公開用のサンプルです。パスワード・トークン・APIキー・個人情報を含めないこと。

## 自作コマンド (.zshrc)

`.zshrc` にコマンド(関数・エイリアス・キーバインド)を追加したら、定義の真上に `#@ 使い方 | 説明` の注釈を必ず書くこと。`helpme` がこの注釈を読んで一覧を生成しているため、書き忘れると一覧に出ず存在を忘れられる。補足は `#@+` で続ける。使い方の部分は桁揃えのため ASCII で書き、日本語は説明側に置く。

## Homebrew

パッケージをインストールする前に必ず `brew update` を実行すること。

## 設定の編集・適用・検証

- ソースはこのリポジトリ。共通設定は`.zshrc`、`.gitconfig`、`.config/`、エージェントの共通指示は`shared/`、マシン固有の設定は`hosts/`にある。
- `~/.zshrc`や`~/.config/`など、ホームディレクトリに適用された設定は直接編集しない。作業ブランチ上のソースを編集する。アプリ内でしか設定できない項目や既存の手動設定はREADMEの手順を参照する。
- 適用は`~/dotfiles/install.sh`。パッケージ更新、macOSの設定変更、リンク作成を行うので、適用する内容を確認してから正規のチェックアウトで実行する。
- 検証は`~/dotfiles/bin/dotfiles doctor`。適用済みのリンクとLaunchAgent、および実行ディレクトリでmiseが選ぶバージョンを確認する。作業ブランチでは変更したファイルの構文と差分も確認する。
- 非対話実行では対象のプロジェクトに移動して`mise exec -- <command>`を使う。選択中のバージョンは`mise current`で確認する。Node.jsやGoの更新候補を見つけたら、現在のバージョンと候補を作業報告に記載する。
- 自動生成物には形式が許す場合に生成元を示す「DO NOT EDIT」ヘッダーを付ける。コメントを許さないファイルはREADMEに生成手順を書く。

## ツールを追加する順序

1. インストール元を決める。miseで管理するランタイムは`.config/mise/config.toml`に宣言し、適用後に`mise install <tool>`で導入する。Homebrewで導入する場合は`brew update`、対象の`brew install`、`./scripts/dump-brewfile.sh`の順で実行し、Brewfileの差分を確認する。
2. 必要な設定は`.config/<tool>/`に、シェルスクリプトは`bin/`に置く。マシン固有の設定やLaunchAgentは`hosts/<マシン名>/`に置く。
3. シンボリックリンクの配置が必要なら`.config/mise/config.toml`の`[dotfiles]`を更新し、`mise dotfiles apply`（または`~/dotfiles/install.sh`）で適用する。LaunchAgent登録やスクリプト処理が必要なら`install.sh`を更新する。GUI操作などの手動手順は理由とともにREADMEに記載する。
4. 変更箇所を検証して作業ブランチからPRを作る。適用後は`~/dotfiles/bin/dotfiles doctor`と追加したツールの起動確認を行う。
