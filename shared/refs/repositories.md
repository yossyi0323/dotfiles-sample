## リポジトリ配置 (ghq / `~/src`)

ghq root は `~/src`、配置は `~/src/<host>/<owner>/<repo>`。生きた一覧は `ghq list` が正で、
以下は「それぞれが何であるか」の対応表。`g new` / `ghq get` でリポジトリが増えたらここに1行足す。

### 自分のリポジトリ（例）

| repo | 何であるか |
|---|---|
| `dotfiles` | この Mac の設定。実体は `~/dotfiles` で、`~/src/github.com/<owner>/dotfiles` はそこへのシンボリックリンク |
| `sample-app` | 個人開発のアプリの例。リポジトリ内の `CLAUDE.md` に運用ルールを書く |

### worktree

`gwt <branch>` が作る worktree は `<リポジトリ>.worktrees/<ブランチ名>`（ghq root 配下なので
`ghq list` にも載る）。
