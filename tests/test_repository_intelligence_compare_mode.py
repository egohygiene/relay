# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Closed manual Compare selection and ordinary data-only preview orchestration."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = '.github/workflows/repository-intelligence.yml'
BASE = '7c5fe2b5e06d88fbf3c88fc5df61cab5b473b4c9'
OWNER = 'db2469f10fc4bf75dd7ff9dbb73467d8322a94dd'
SELECTION = '.github/repository-intelligence-compare-baseline.json'


class CompareMode(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = (ROOT / WORKFLOW).read_text()
        cls.workflow = yaml.load(cls.text, Loader=yaml.BaseLoader)
        cls.job = cls.workflow['jobs']['snapshot_compare']
        cls.steps = {step.get('id'): step for step in cls.job['steps'] if step.get('id')}
        cls.selection = json.loads((ROOT / SELECTION).read_text())

    def selected(self, raw=None, *, file_link=False, directory_link=False):
        with tempfile.TemporaryDirectory() as temporary:
            top = Path(temporary)
            root = top / 'checkout'
            root.mkdir()
            external = top / 'external'
            external.mkdir()
            parent = root / '.github'
            if directory_link:
                parent.symlink_to(external, target_is_directory=True)
            else:
                parent.mkdir()
            path = root / SELECTION
            if raw is not None:
                if file_link:
                    target = external / 'baseline.json'
                    target.write_bytes(raw)
                    path.symlink_to(target)
                else:
                    path.write_bytes(raw)
            output = top / 'outputs'
            output.touch()
            result = subprocess.run(['bash', '-c', self.steps['baseline']['run']],
                env={**os.environ, 'GITHUB_WORKSPACE': str(root), 'GITHUB_OUTPUT': str(output)},
                capture_output=True, text=True)
            return result, output.read_text()

    def policy(self, **overrides):
        with tempfile.TemporaryDirectory() as temporary:
            out = Path(temporary) / 'outputs'
            out.touch()
            env = {**os.environ, 'ARTIFACT_MODE': 'snapshot-compare', 'ARTIFACT_EVENT': 'workflow_dispatch',
                'ARTIFACT_VISIBILITY': 'public', 'ARTIFACT_REPOSITORY': 'egohygiene/relay',
                'ARTIFACT_RETENTION_DAYS': '30', 'GITHUB_OUTPUT': str(out), **overrides}
            result = subprocess.run(['bash', '-c', self.workflow['jobs']['artifact_policy']['steps'][0]['run']],
                env=env, capture_output=True, text=True)
            return result, out.read_text()

    def test_default_and_existing_data_jobs_and_input_count_remain_exact(self):
        old = yaml.load(subprocess.check_output(['git', 'show', BASE + ':' + WORKFLOW], cwd=ROOT), Loader=yaml.BaseLoader)
        for name in ['generate', 'snapshot_seed', 'fleet']:
            self.assertEqual(self.workflow['jobs'][name], old['jobs'][name])
        self.assertEqual(self.workflow['concurrency'], old['concurrency'])
        self.assertEqual(self.workflow['permissions'], old['permissions'])
        self.assertEqual(len(self.workflow['on']['workflow_dispatch']['inputs']), 25)
        for kind in ['workflow_dispatch', 'workflow_call']:
            self.assertEqual(self.workflow['on'][kind]['inputs']['artifact-mode']['default'], 'site')

    def test_manual_public_relay_gate_precedes_checkout(self):
        result, out = self.policy()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(out.startswith('as-of='))
        for changed in [{'ARTIFACT_EVENT':'push'}, {'ARTIFACT_EVENT':'pull_request'},
                        {'ARTIFACT_EVENT':'pull_request_target'}, {'ARTIFACT_VISIBILITY':'private'},
                        {'ARTIFACT_REPOSITORY':'other/relay'}, {'ARTIFACT_MODE':'snapshot-compare\nsite'}]:
            result, out = self.policy(**changed)
            self.assertNotEqual(result.returncode, 0, changed)
            self.assertEqual(out, '')
        self.assertEqual(self.job['needs'], 'artifact_policy')
        self.assertEqual(self.job['if'], "${{ inputs.artifact-mode == 'snapshot-compare' }}")
        self.assertEqual(self.job['permissions'], {'contents':'read', 'actions':'read'})
        self.assertNotIn('environment', self.job)

    def test_actual_complete_selection_is_transferred_as_data_only(self):
        result, out = self.selected(json.dumps(self.selection).encode())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(dict(line.split('=', 1) for line in out.splitlines()), self.selection)

    def test_missing_incomplete_extra_duplicate_and_wrong_typed_selection_fail_closed(self):
        values = [None, b'{}', b'[]', b'{"lease":"a","lease":"b"}']
        for key in self.selection:
            wrong = dict(self.selection)
            wrong.pop(key)
            values.append(json.dumps(wrong).encode())
        for changed in [{'extra':'untrusted'}, {'run_id':1}, {'run_attempt':True},
                        {'artifact_id':'0'}, {'lease':'none'}, {'source_commit':'main'},
                        {'artifact_digest':'$(false)'}, {'lease':'a'*64+':'+'b'*64+'\n'}]:
            values.append(json.dumps({**self.selection, **changed}).encode())
        for raw in values:
            result, out = self.selected(raw)
            self.assertNotEqual(result.returncode, 0, raw)
            self.assertEqual(out, '')

    def test_symlinked_or_oversized_selection_emits_no_output(self):
        raw = json.dumps(self.selection).encode()
        for options in [{'file_link':True}, {'directory_link':True}]:
            result, out = self.selected(raw, **options)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(out, '')
        result, out = self.selected(raw + b' ' * 2048)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(out, '')

    def test_native_collection_and_compare_use_the_same_exact_supported_owner(self):
        collect = self.steps['comparison_collection']
        compare = self.steps['compare']
        self.assertEqual(collect['uses'], 'egohygiene/relay/actions/repository-intelligence@' + OWNER)
        self.assertEqual(compare['uses'], 'egohygiene/relay/actions/repository-intelligence-compare-artifact@' + OWNER)
        self.assertEqual(collect['with']['output-directory'], compare['with']['intelligence-directory'])
        self.assertEqual(collect['with']['as-of'], compare['with']['as-of'])
        self.assertEqual(compare['with']['normalization-profile'], 'legacy-adr')
        for key, output in [('expected-baseline','lease'),('baseline-artifact-id','artifact_id'),
                           ('baseline-artifact-digest','artifact_digest'),('baseline-source-commit','source_commit'),
                           ('baseline-run-id','run_id'),('baseline-run-attempt','run_attempt')]:
            self.assertEqual(compare['with'][key], '${{ steps.baseline.outputs.' + output + ' }}')
        spec = importlib.util.spec_from_file_location('compare_mode_layout', ROOT / 'actions/repository-intelligence/scripts/prepare_output_directory.py')
        native = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(native)
        with tempfile.TemporaryDirectory() as temporary:
            value = native.validate_directory_layout(Path(temporary), collect['with']['output-directory'], collect['with']['work-directory'], '.reports')
            self.assertEqual(value['output-directory'].name, 'intelligence')

    def test_artifact_scope_is_exact_and_has_no_publication_authority(self):
        self.assertEqual(self.steps['comparison_upload']['with']['path'], '${{ steps.compare.outputs.comparison-path }}')
        self.assertEqual(self.steps['preview_upload']['with']['path'], self.steps['compare']['with']['intelligence-directory'])
        for key in ['comparison_upload', 'preview_upload']:
            step = self.steps[key]
            self.assertEqual(step['if'], "${{ steps.compare.outputs.comparison-path != '' }}")
            self.assertEqual(step['with']['overwrite'], 'false')
            self.assertEqual(step['with']['if-no-files-found'], 'error')
        body = self.text.split('  snapshot_compare:',1)[1].split('  fleet:',1)[0]
        for forbidden in ['secrets.', 'github.token', 'deploy-pages', 'upload-pages-artifact', 'id-token:', 'pages:']:
            self.assertNotIn(forbidden, body)

    def test_success_gate_cannot_substitute_upload_success_for_comparison_or_composition(self):
        env = {'COMPARISON_STATUS':'partial', 'COMPOSITION_STATUS':'refreshed',
            **{name:'1' for name in ['SNAPSHOT_ID','RECEIPT_ID','COMPARISON_ID','PREVIEW_ID']},
            **{name:'a'*64 for name in ['SNAPSHOT_DIGEST','RECEIPT_DIGEST','COMPARISON_DIGEST','PREVIEW_DIGEST','FINAL_MANIFEST','FINAL_BUNDLE']}}
        script = self.job['steps'][-1]['run']
        self.assertEqual(subprocess.run(['bash','-c',script], env={**os.environ,**env}, capture_output=True).returncode,0)
        for key in env:
            self.assertNotEqual(subprocess.run(['bash','-c',script], env={**os.environ,**env,key:''}, capture_output=True).returncode,0,key)
        for state in ['unavailable','error','']:
            self.assertNotEqual(subprocess.run(['bash','-c',script], env={**os.environ,**env,'COMPARISON_STATUS':state}, capture_output=True).returncode,0)


if __name__ == '__main__':
    unittest.main()
