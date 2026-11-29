import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]


class PromptChecklistHookTests(unittest.TestCase):
    def test_prompt_context_uses_shared_checklist(self):
        checklist = ROOT / "shared/refs/checklist.md"
        expected = checklist.read_text(encoding="utf-8").strip()
        self.assertIn("\n- [ ] ", expected)

        result = subprocess.run(
            [sys.executable, str(ROOT / "claude/hooks/prompt-checklist.py")],
            input="{}",
            text=True,
            capture_output=True,
            check=True,
        )
        output = json.loads(result.stdout)
        self.assertTrue(output["suppressOutput"])
        hook = output["hookSpecificOutput"]
        self.assertEqual(hook["hookEventName"], "UserPromptSubmit")
        self.assertEqual(hook["additionalContext"].partition("\n\n")[2], expected)
