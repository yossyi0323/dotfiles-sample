#!/usr/bin/env python3
"""一時的なローカルリポジトリでpush先の検査を確認する。"""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

hooks = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / 'git-hooks'
with tempfile.TemporaryDirectory(prefix='push-guard-test-') as directory:
    root = Path(directory)
    config = root / 'gitconfig'
    config.write_text('[core]\n hooksPath = "' + hooks.as_posix() + '"\n[user]\n name = Guard Test\n email = guard@example.invalid\n', encoding='utf-8')
    env = dict(os.environ, GIT_CONFIG_GLOBAL=str(config), GIT_CONFIG_NOSYSTEM='1')
    def git(*args, ok=True):
        result = subprocess.run(['git', *args], env=env, text=True, capture_output=True)
        if ok and result.returncode:
            raise AssertionError(result.stderr)
        return result
    remote, work = root / 'remote.git', root / 'work'
    git('init', '--bare', str(remote))
    git('init', '-b', 'feature', str(work))
    git('-C', str(work), 'commit', '--allow-empty', '-m', 'Fixture')
    git('-C', str(work), 'remote', 'add', 'origin', str(remote))
    oid = git('-C', str(work), 'rev-parse', 'HEAD').stdout.strip()
    https_url = 'https://github.com/owner/protected-repo.git'

    def check_push(remote_name, url, *branches, rejected=False):
        updates = ''.join(
            f'refs/heads/feature {oid} refs/heads/{branch} {"0" * len(oid)}\n'
            for branch in branches
        )
        result = subprocess.run(
            ['sh', str(hooks / 'pre-push'), remote_name, url],
            cwd=work, env=env, input=updates, text=True, capture_output=True,
        )
        assert result.returncode == int(rejected), result.stderr
        if rejected:
            assert 'Push rejected:' in result.stderr, result.stderr

    for ref in ('main', 'master', 'trunk'):
        check_push('origin', https_url, ref, rejected=True)
    ssh_url = 'git@github.com:owner/protected-repo.git'
    check_push(ssh_url, ssh_url, 'main', rejected=True)
    check_push('origin', https_url, 'new-feature', 'main', rejected=True)
    git('-C', str(work), 'symbolic-ref', 'refs/remotes/origin/HEAD', 'refs/remotes/origin/release')
    check_push('origin', https_url, 'release', rejected=True)
    check_push('origin', https_url, 'feature')
    for repo in ('dotfiles', 'notes', 'sample-app', 'protected-repo-fork'):
        check_push('origin', f'https://github.com/owner/{repo}.git', 'main')
    git('-C', str(work), 'push', 'origin', 'HEAD:refs/heads/main')
    # 既存のpre-pushには元の入力を渡す。
    old_hook = work / '.git/hooks/pre-push'
    old_hook.write_text('#!/bin/sh\ncat > hook-input.txt\n', encoding='utf-8')
    old_hook.chmod(0o755)
    git('-C', str(work), 'push', 'origin', 'HEAD:refs/heads/feature')
    assert 'refs/heads/feature' in (work / 'hook-input.txt').read_text()
    print('PASS: protected refs, URL refspec, multi-ref rejection, unprotected repository push, default branch, feature push, existing hook forwarding')
