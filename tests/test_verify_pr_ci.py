import contextlib
import importlib.machinery
import importlib.util
import io
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / 'bin/verify-pr-ci'
loader = importlib.machinery.SourceFileLoader('verify_pr_ci', str(path))
spec = importlib.util.spec_from_loader(loader.name, loader)
module = importlib.util.module_from_spec(spec)
loader.exec_module(module)


class VerificationTests(unittest.TestCase):
    def run_checks(self, buckets, heads=('sha', 'sha')):
        heads = iter(heads)
        def query(*args):
            if args[1] == 'view':
                return {'headRefOid': next(heads)}
            return [{'name': 'check', 'bucket': bucket} for bucket in buckets]
        with contextlib.redirect_stdout(io.StringIO()):
            module.verify('owner/repo', '14', 'sha', query)

    def test_push_failure_cannot_be_hidden_by_pr_success(self):
        with self.assertRaises(RuntimeError):
            self.run_checks(['pass', 'fail'])

    def test_all_pass(self):
        self.run_checks(['pass', 'pass'])

    def test_pending_and_unknown_are_not_success(self):
        for bucket in ['pending', 'cancel', 'skipping', 'unknown']:
            with self.subTest(bucket=bucket), self.assertRaises(RuntimeError):
                self.run_checks(['pass', bucket])

    def test_empty_is_not_success(self):
        with self.assertRaises(RuntimeError):
            self.run_checks([])

    def test_wrong_commit(self):
        with self.assertRaises(RuntimeError):
            self.run_checks(['pass'], ('other',))

    def test_changed_commit(self):
        with self.assertRaises(RuntimeError):
            self.run_checks(['pass'], ('sha', 'other'))


if __name__ == '__main__':
    unittest.main()
