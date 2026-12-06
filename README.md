# dotfiles-sample

普段使用している非公開の `dotfiles` から、個人情報や個人固有の設定を除いた公開用サンプルリポジトリです。

## セットアップ

### 1. Homebrew をインストール

```sh
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/homebrew/install/HEAD/install.sh)"
```

### 2. リポジトリをクローン

```sh
git clone https://github.com/yossyi0323/dotfiles-sample.git ~/dotfiles
```

### 3. セットアップを実行

`install.sh`は既存の`~/.zshrc`や`~/.gitconfig`を確認なしで置き換えることがある。設定済みのMacで試す場合は、先に既存の設定をバックアップすること。

```sh
~/dotfiles/install.sh
```

パッケージのインストールと、`mise dotfiles`によるシンボリックリンクの作成を自動で行う。
シンボリックリンクだけを再適用したい場合は`mise dotfiles apply`（確認は`mise dotfiles status`）を直接実行できる。

リポジトリの実体は`~/dotfiles`に置き、ghq配下の`~/src/github.com/<owner>/dotfiles`からシンボリックリンクを張る運用にしている。`install.sh`や`mise dotfiles`が前提とする`~/dotfiles`を保ちつつ、`Ctrl+O`のghq一覧からも移動できるようにするため。

Git のユーザー名・メールアドレスなど個人固有の値は `~/.gitconfig.local`、マシン固有のシェル設定は `~/.zshrc.local` に置く。

## 非対話シェルでmiseを使う

シェルスクリプト、エディタのタスク、AIエージェントからは、対象プロジェクトのディレクトリで
`mise exec -- <command>`を実行する。`.zshrc`の`mise activate`を読み込まなくても、
そのディレクトリに適用されるmise設定でコマンドが実行される。

```sh
mise current
mise exec -- node --version
mise exec -- go version
```

グローバル設定ではNode.jsのLTSとGoの最新安定リリースを意図的に追う。
実行環境の再現性が必要なプロジェクトでは、プロジェクト側のmise設定で具体的なバージョンを指定する。
更新候補は`mise outdated node go`で確認できる。更新する場合は`mise upgrade node go`を実行してから`mise current`で確認する。

## 環境の診断

```sh
dotfiles doctor
```

主要なシンボリックリンク、実行したディレクトリでmiseが選ぶバージョン、
現在のユーザーのGUIセッションにおけるLaunchAgentの登録状態とplistの配置を表示する。
設定の変更やサービスの開始・停止は行わない。
診断で問題や確認できない項目があれば終了ステータスは1になる。

コマンドのリンクを作成する前は、`~/dotfiles/bin/dotfiles doctor`で実行できる。

## macOSのウィンドウ操作

`install.sh`は、英語表示のウィンドウメニュー用ショートカットを登録する。
共通の修飾キーはCommand＋Control。

| 操作 | 追加で押すキー |
| --- | --- |
| 左半分・下半分・上半分・右半分に配置 | H・J・K・L |
| 最大化 | F |
| 元のサイズに戻す | R |
| 操作中のウィンドウを左にして2つ並べる | Shift＋H |
| 操作中のウィンドウを右にして2つ並べる | Shift＋L |

設定だけを適用する場合は、次を実行する。

```sh
bash ~/dotfiles/macos/window-shortcuts.sh
```

起動済みのアプリは終了して開き直すと新しい設定を読み込む。
Command＋Control＋Fを最大化に使うため、英語のフルスクリーンメニューの
ショートカットをCommand＋Control＋Option＋Fに変更する。
その他のメニュー用ショートカットは保持する。

## 自作コマンド

`.zshrc` で定義している自作コマンドは `helpme` で一覧できる。

```sh
helpme          # 一覧(説明付き)
helpme g new    # 個別の詳細
```

一覧はヘルプ本文を別に持たず、`.zshrc` 内の `#@` 注釈から生成している。コマンドを追加したら、定義の真上に1行足せばそのまま載る。

```sh
#@ 使い方 | 短い説明
#@+ 補足説明(複数行書ける。helpme <コマンド名> のときだけ表示される)
```

使い方の部分は桁揃えのため ASCII で書く(日本語は説明側に書く)。

## 自動生成ファイルの更新

`Brewfile`はHomebrewのインストール状態から生成する。更新には次のコマンドを使用する。
生成が成功すると、生成元を示すヘッダー付きでBrewfileが置き換わる。

```sh
~/dotfiles/scripts/dump-brewfile.sh
```

`.config/nvim/lazy-lock.json`はlazy.nvimがプラグインのリビジョンを記録するJSONファイル。
更新にはNeovimの`:Lazy update`を使い、生成された差分を確認する。

## マシン固有の設定

マシン固有の設定は[`hosts/`](hosts/README.md)で管理する。

## shared/ — AIエージェントに共通で渡すもの

ツールを問わず渡したい指示・参考資料は `shared/` に実体を置き、各ツールが読む場所へ symlink する。
Claude Code と Codex で内容がずれないようにするため、コピーを作らない。

```
shared/
├── instructions.md          # 全セッションに読み込まれるグローバル指示の例
│                            #   → ~/.claude/CLAUDE.md, ~/.codex/AGENTS.md
├── refs/                    # 長いので指示本体に直接書かない資料の例
│   ├── checklist.md         #   回答前の確認チェックリスト例
│   └── repositories.md      #   ghq・worktreeの配置例
└── skills/
    └── example-skill/       # 共通スキルの配置例。refs/checklist.md を読む
                             #   → ~/.claude/skills/example-skill, ~/.agents/skills/example-skill
```

symlinkはすべて`install.sh`が張る。Codexのスキル置き場は`~/.codex/skills`ではなく`~/.agents/skills`。

`refs/`のファイルは自動では読まれない。読ませるには、`instructions.md`かスキルから絶対パスで
「読む」と指示する。`@`によるimportはClaude Codeだけの機能で、Codexには伝わらないので使わない。

`instructions.md`に書くのは、作業ディレクトリに関係なく当てはまる規則だけ。特定のリポジトリでしか
意味がない規則はそのリポジトリの`CLAUDE.md`に、セッションを越えて覚えておきたい事実は
`~/.claude/projects/*/memory/`に置く。

### チェックリストを毎ターン入れるフック

チェックリストは`shared/refs/checklist.md`で編集する。`example-skill`も同じファイルを参照する。
Claude CodeとCodexはメッセージ送信時に`claude/hooks/prompt-checklist.py`を実行し、
チェックリストを`additionalContext`として読み込む。
`additionalContextLimit: 0`により、Codexにも省略せず全文を渡す。
`install.sh`で作成する`~/.codex/hooks.json`のシンボリックリンクから、この設定が読み込まれる。

## Claude Codeのユーザー設定

`claude/settings.json`でモデル、表示、権限、Remote Control、点検フックを管理する。
`install.sh`または次のコマンドで、Claude Codeが書き換え可能な通常ファイル
`~/.claude/settings.json`へ適用する。

```sh
python3 ~/dotfiles/scripts/apply-claude-settings.py
python3 ~/dotfiles/scripts/apply-claude-settings.py --check
```

適用時は既存のJSONに管理対象の項目を重ねる。管理対象の値や配列はソースの内容を使い、
ソースにない項目は残す。`permissions.allow`と`hooks.UserPromptSubmit`は配列全体を管理する。
Claude Codeの画面で管理対象の値を変えた場合、設定を維持するにはソースにも反映する。
認証情報やローカルだけの値はコミットしない。

## Codex を Claude Code と同じ設定で動かす

Claude Code と Codex を併用している。指示・メモリ・スキル・権限の考え方を Codex 側にも揃える。

| Claude Code | Codex | 方法 |
| --- | --- | --- |
| `~/.claude/CLAUDE.md` | `~/.codex/AGENTS.md` | どちらも `shared/instructions.md` への symlink (`install.sh`) |
| リポジトリの `CLAUDE.md` | 同じファイル | `project_doc_fallback_filenames = ["CLAUDE.md"]` |
| `~/.claude/projects/*/memory/` | 同じディレクトリを読み書き | SessionStart フック `codex/hooks/claude-memory.sh` |
| `~/.claude/skills/hunk-review` | `~/.agents/skills/hunk-review` | symlink (`install.sh`) |
| auto モード | `approvals_reviewer = "auto_review"` | `config.toml` |
| `effortLevel: high` | `model_reasoning_effort = "high"` | `config.toml` |
| claude.ai コネクタ | Codex プラグイン | 利用するサービスのプラグインを揃える（例：カレンダー、メール、Slack等） |

`~/.codex/config.toml` は Codex アプリがバージョン番号やパスを書き換えるため symlink にせず、以下を手で入れる:

```toml
model_reasoning_effort = "high"
approval_policy = "on-request"
approvals_reviewer = "auto_review"
sandbox_mode = "workspace-write"
project_doc_fallback_filenames = ["CLAUDE.md"]

[features]
hooks = true

[sandbox_workspace_write]
network_access = true
```

リポジトリ内のディレクトリ名を `.codex/` にしないこと。dotfiles 自体が Codex の信頼済みプロジェクトなので、`.codex/hooks.json` だとプロジェクト用フックとしても読まれ、ここで作業するときにメモリが二重に渡される。

## PRの全CIチェックの検証（verify-pr-ci）

`verify-pr-ci OWNER/REPO PR --sha FULL_HEAD_SHA`は、GitHub CLI経由でPRの全チェックを取得し、workflow名やイベント起点、required設定などで絞り込まずに検査する。チェック一覧が空でなく、すべてのチェックが通過し、検査前後でPRのheadコミットが指定したSHAと一致した場合だけ終了ステータス0を返す。実行中、失敗、キャンセル、スキップ、チェックなし、取得失敗、検査中のhead変更はいずれも0以外の終了ステータスを返す。新たにpushした後は再実行が必要。

`install.sh`でコマンドを配置する。GitHub CLIでのログインが必要。失敗時の挙動は`python3 -m unittest discover -s tests -p 'test_verify_pr_ci.py'`で検証できる。

## mainへの直push防止

設定方法と検証手順は[Gitフックの説明](git-hooks/README.md)を参照。

## テストの実行

GitHub ActionsはPRと`main`へのpushでテストを実行する。ローカルでもリポジトリ直下から同じコマンドを実行できる。

```sh
python3 -m unittest discover -s tests
python3 tests/test-push-guard.py
```
