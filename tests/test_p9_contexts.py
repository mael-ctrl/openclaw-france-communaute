"""GitHub rejects runner.* at jobs.<job_id>.env, before any job starts."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class JobEnvironmentContexts(unittest.TestCase):
    def test_job_paths_use_available_workspace_context(self):
        workflow = json.loads((ROOT / '.github/workflows/qualification-artifacts.yml').read_bytes())
        for role, job in workflow['jobs'].items():
            with self.subTest(role=role):
                self.assertEqual(job['env'], {
                    'TOOL_ROOT': '${{ github.workspace }}/p9-bootstrap-' + role,
                    'WORK_ROOT': '${{ github.workspace }}/p9-' + role,
                })
                self.assertFalse(any('checkout' in step.get('uses', '') for step in job['steps']))
                self.assertEqual(job['permissions'], {'actions': 'read'})


if __name__ == '__main__':
    unittest.main()
