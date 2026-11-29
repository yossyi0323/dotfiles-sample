# mainへの直pushを防ぐ設定

`pre-push`フックが、`owner/protected-repo`の`main`・`master`・`trunk`へのpushを拒否する。
`origin/HEAD`などに記録されているデフォルトブランチも対象。
push先を検査するので、別の作業ブランチからmainを指定しても拒否する。
作業ブランチへのpushとPR作成はできる。マージは本人が行う。
他のリポジトリでは個別のGitフックやGitHub側のルールが適用される。

## 設定

Macでは`install.sh`が`core.hooksPath`を設定する。
Windowsでは、このリポジトリで`powershell -File scripts/install-git-guard.ps1`を実行する。

共通フックの設定は通常の`.git/hooks`より優先される。
既存の`pre-push`があれば、検査後に呼び出す。
ほかのフックを使うリポジトリには個別の調整が必要。
GitHub API経由の操作は、このGitフックの対象外。

## 検証

`python3 tests/test-push-guard.py`を実行する（Windowsでは`python`）。
一時的なローカルリポジトリで拒否と許可を検証し、GitHubにはpushしない。
