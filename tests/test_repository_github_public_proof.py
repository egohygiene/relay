# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT
"""Public Git access and exact REST identity are independent bounded fences."""

import contextlib
import copy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest import mock
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request

SCRIPT = Path(__file__).resolve().parents[1] / 'actions/repository-intelligence-github-sources/scripts/capture_github_sources.py'
SPEC = importlib.util.spec_from_file_location('public_proof', SCRIPT)
capture = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(capture)
REPOSITORY = 'egohygiene/identity'
IDENTITY = {'private': False, 'visibility': 'public', 'full_name': REPOSITORY, 'id': 42}
SOURCE = '1' * 40
OBSERVED = '2026-12-09T10:30:00Z'


def packet(value):
    value = value.encode() if isinstance(value, str) else value
    return f'{len(value) + 4:04x}'.encode() + value


ADVERTISEMENT = packet('version 2\n') + packet('agent=git/provider\n') + packet('ls-refs=unborn\n') + packet('object-format=sha1\n') + b'0000'
# A different HEAD is intentional: public access must not change represented source.
HEAD = packet('2' * 40 + ' HEAD\n') + b'0000'


class Response:
    status = 200

    def __init__(self, body, url, content_type='application/json', *, length=True):
        self.stream = io.BytesIO(body)
        self.url = url
        self.headers = {'Content-Type': content_type}
        if length:
            self.headers['Content-Length'] = str(len(body))

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def geturl(self):
        return self.url

    def read(self, limit):
        return self.stream.read(limit)


class Provider:
    def __init__(self, *, advertisement=ADVERTISEMENT, head=HEAD, identities=None,
                 release_failure=False, wrong_source=False):
        self.advertisement, self.head = advertisement, head
        self.identities = iter(identities or [copy.deepcopy(IDENTITY), copy.deepcopy(IDENTITY)])
        self.calls = []
        self.release_failure, self.wrong_source = release_failure, wrong_source

    def open(self, request, timeout):
        self.calls.append((request, timeout))
        url = request.full_url
        if url.startswith('https://github.com/'):
            if request.get_method() == 'GET':
                return Response(self.advertisement, url, 'application/x-git-upload-pack-advertisement')
            return Response(self.head, url, 'application/x-git-upload-pack-result')
        path = urlsplit(url).path.removeprefix('/repos/' + REPOSITORY)
        if path == '':
            data = next(self.identities)
        elif path == '/commits/' + SOURCE:
            data = {'sha': '3' * 40 if self.wrong_source else SOURCE}
        elif path == '/issues':
            data = [{'id': 100, 'number': 1, 'state': 'open', 'state_reason': None, 'title': 'Public work',
                     'created_at': OBSERVED, 'updated_at': OBSERVED, 'closed_at': None}]
        elif path == '/pulls':
            data = []
        elif path.endswith('/check-runs'):
            data = {'total_count': 0, 'check_runs': []}
        elif path == '/releases':
            if self.release_failure:
                raise HTTPError(url, 429, 'RAW_BODY_SENTINEL', {'X-RateLimit-Remaining': '0'}, None)
            data = [{'id': 77, 'draft': False, 'tag_name': 'v1.0.0', 'prerelease': False,
                     'published_at': OBSERVED, 'name': 'Public release'}]
        elif path == '/git/ref/tags/v1.0.0':
            data = {'ref': 'refs/tags/v1.0.0', 'object': {'type': 'commit', 'sha': '2' * 40}}
        elif path == '/releases/77/assets':
            data = []
        else:
            raise AssertionError('unexpected fixed-route request')
        return Response(json.dumps(data).encode(), url)


class PublicProofTests(unittest.TestCase):
    def client(self, provider=None, token='SYNTHETIC_TEST_TOKEN'):
        provider = provider or Provider()
        with mock.patch.object(capture, 'build_opener', return_value=provider):
            client = capture.Client(REPOSITORY, token)
        return client, provider

    def collect(self, module, provider, directory):
        root = Path(directory) / 'checkout'
        runner = Path(directory) / 'runner'
        root.mkdir(); runner.mkdir()
        output = runner / 'outputs'; output.touch()
        args = SimpleNamespace(repository=REPOSITORY, repository_id=42, source_commit=SOURCE,
            repository_root=str(root), runner_temp=str(runner), sources='work,health,releases',
            maximum_pages=3, maximum_work_records=256, maximum_age_seconds=86400,
            include_titles=True, github_output=str(output))
        with mock.patch.object(module, 'build_opener', return_value=provider), \
                mock.patch.object(module, 'source_exists', return_value=True), \
                mock.patch.object(module, 'now', return_value=OBSERVED), \
                mock.patch.dict(module.os.environ, {'RELAY_GITHUB_READ_TOKEN': 'SYNTHETIC_TEST_TOKEN'}):
            module.capture(args)
        values = dict(line.split('=', 1) for line in output.read_text().splitlines())
        source = Path(values['source-directory'])
        return {p.name: p.read_bytes() for p in source.iterdir()}, json.loads(Path(values['producer-receipt']).read_bytes())

    def test_negotiation_actual_head_and_exact_metadata_use_three_shared_requests(self):
        client, provider = self.client()
        client.public_identity(REPOSITORY, 42)
        self.assertEqual(client.requests, 3)
        self.assertEqual([r.get_method() for r, _ in provider.calls], ['GET', 'POST', 'GET'])
        self.assertEqual([urlsplit(r.full_url).netloc for r, _ in provider.calls], ['github.com', 'github.com', 'api.github.com'])
        self.assertEqual(client.bytes, len(ADVERTISEMENT) + len(HEAD) + len(json.dumps(IDENTITY).encode()))
        rpc = provider.calls[1][0]
        self.assertEqual(rpc.data, packet('command=ls-refs\n') + b'0001' + packet('ref-prefix HEAD\n') + b'0000')
        self.assertTrue(all(0 < timeout <= 15 for _, timeout in provider.calls))

    def test_git_never_receives_auth_or_cookies_and_metadata_token_is_optional(self):
        for token in ('SYNTHETIC_TEST_TOKEN', ''):
            with self.subTest(token_present=bool(token)):
                client, provider = self.client(token=token)
                client.public_identity(REPOSITORY, 42)
                for request, _ in provider.calls[:2]:
                    headers = {k.lower(): v for k, v in request.header_items()}
                    self.assertFalse(set(headers) & {'authorization', 'cookie', 'cookie2'})
                    self.assertEqual(headers['git-protocol'], 'version=2')
                headers = {k.lower(): v for k, v in provider.calls[2][0].header_items()}
                self.assertEqual(headers.get('authorization'), 'Bearer ' + token if token else None)

    def test_missing_read_access_or_http_redirect_does_not_fall_back_to_rest(self):
        for status in (401, 404, 302, 429, 503):
            client, provider = self.client()
            problem = HTTPError('https://github.com/' + REPOSITORY + '.git/info/refs', status,
                'ghp_NONSECRET_SENTINEL', {}, io.BytesIO(b'RAW_PROVIDER_BODY'))
            with self.subTest(status=status), mock.patch.object(provider, 'open', side_effect=problem) as opened:
                with self.assertRaises(capture.CaptureError):
                    client.public_identity(REPOSITORY, 42)
                self.assertEqual(opened.call_count, 1)
                self.assertEqual(client.requests, 1)
                self.assertEqual(client.bytes, 0)
        self.assertIsNone(capture.NoRedirect().redirect_request(None, None, 302, None, {}, 'https://example.org/'))

    def test_capabilities_without_actual_head_never_admit_public_access(self):
        for head in (ADVERTISEMENT, b'0000', packet('ERR token=NONSECRET_SENTINEL\n') + b'0000',
                     packet('2' * 40 + ' refs/heads/main\n') + b'0000', HEAD + HEAD,
                     packet('0' * 40 + ' HEAD\n') + b'0000', HEAD[:-4], HEAD + b'0000',
                     packet('2' * 40 + ' HEAD symref-target:refs/heads/main\n') + b'0000'):
            with self.subTest(kind=len(head)):
                client, provider = self.client(Provider(head=head))
                with self.assertRaisesRegex(capture.CaptureError, 'PUBLIC_ADMISSION'):
                    client.public_identity(REPOSITORY, 42)
                self.assertEqual(len(provider.calls), 2)

    def test_malformed_unsupported_or_oversized_advertisements_fail_closed(self):
        bad = [b'zzzz', b'0001', packet('version 2\n'), b'0000', b'000eversion 2\n0000TRAIL',
               packet('version 1\n') + b'0000', packet('version 2\n') + b'0000',
               packet('version 2\n') + packet('ls-refs\n') + packet('ls-refs=unborn\n') + b'0000',
               packet('version 2\n') + packet('ls-refs\n') + packet('object-format=sha256\n') + b'0000',
               packet(b'version 2\x00\n') + b'0000', b'x' * (capture.MAX_GIT_RESPONSE + 1)]
        for advertisement in bad:
            with self.subTest(length=len(advertisement)):
                client, provider = self.client(Provider(advertisement=advertisement))
                with self.assertRaises(capture.CaptureError):
                    client.public_identity(REPOSITORY, 42)
                self.assertEqual(len(provider.calls), 1)

    def test_smart_http_service_header_is_admitted_only_for_upload_pack(self):
        for service, passed in (('git-upload-pack', True), ('git-receive-pack', False)):
            client, _ = self.client(Provider(advertisement=packet('# service=' + service + '\n') + b'0000' + ADVERTISEMENT))
            if passed:
                client.public_identity(REPOSITORY, 42)
            else:
                with self.assertRaisesRegex(capture.CaptureError, 'PUBLIC_ADMISSION'):
                    client.public_identity(REPOSITORY, 42)

    def test_wrong_content_type_or_final_url_fails_before_rest(self):
        for kind in ('html', 'redirect'):
            client, provider = self.client()
            response = Response(ADVERTISEMENT, 'https://example.org/' if kind == 'redirect' else client.git_origin + 'info/refs?service=git-upload-pack',
                                'text/html' if kind == 'html' else 'application/x-git-upload-pack-advertisement')
            with self.subTest(kind=kind), mock.patch.object(provider, 'open', return_value=response) as opened:
                with self.assertRaisesRegex(capture.CaptureError, 'PUBLIC_ADMISSION'):
                    client.public_identity(REPOSITORY, 42)
                self.assertEqual(opened.call_count, 1)

    def test_authenticated_private_unknown_or_wrong_identity_metadata_is_denied(self):
        bad = [{}, {**IDENTITY, 'private': True}, {**IDENTITY, 'private': None},
               {**IDENTITY, 'visibility': 'internal'}, {**IDENTITY, 'id': 43},
               {**IDENTITY, 'id': True}, {**IDENTITY, 'full_name': 'egohygiene/another'}]
        for identity in bad:
            with self.subTest(identity=identity):
                client, provider = self.client(Provider(identities=[identity]))
                with self.assertRaises(capture.CaptureError):
                    client.public_identity(REPOSITORY, 42)
                self.assertEqual(len(provider.calls), 3)

    def test_metadata_token_denial_never_retries_or_falls_back_to_anonymous(self):
        client, provider = self.client()
        original = provider.open
        def denied(request, timeout):
            if urlsplit(request.full_url).netloc == 'api.github.com':
                provider.calls.append((request, timeout))
                raise HTTPError(request.full_url, 401, 'ghp_NONSECRET_SENTINEL', {}, io.BytesIO(b'RAW_BODY'))
            return original(request, timeout)
        with mock.patch.object(provider, 'open', side_effect=denied):
            with self.assertRaisesRegex(capture.CaptureError, '^access_denied$'):
                client.public_identity(REPOSITORY, 42)
        self.assertEqual(client.requests, 3)
        self.assertEqual(len(provider.calls), 3)

    def test_fixed_routes_and_credential_guard_reject_before_network(self):
        client, provider = self.client()
        requests = [Request('https://example.org/private'),
                    Request(client.git_origin + 'git-receive-pack', method='POST'),
                    Request(client.git_origin + 'git-upload-pack', data=b'', headers={'Authorization': 'Bearer SYNTHETIC'}),
                    Request(client.git_origin + 'info/refs?service=git-upload-pack', headers={'Cookie': 'SYNTHETIC'}),
                    Request('https://api.github.com/repos/' + REPOSITORY, data=b'', method='POST')]
        for request in requests:
            with self.subTest(url=request.full_url), self.assertRaisesRegex(capture.CaptureError, 'INPUT'):
                client.read(request, admission=True)
        self.assertEqual(provider.calls, [])

    def test_request_reserve_leaves_exactly_three_final_proof_calls(self):
        client, provider = self.client()
        client.requests = capture.MAX_REQUESTS - 3
        with self.assertRaisesRegex(capture.CaptureError, 'BOUND'):
            client.get(client.prefix + '/issues')
        self.assertEqual(provider.calls, [])
        client.public_identity(REPOSITORY, 42)
        self.assertEqual(client.requests, 128)
        with self.assertRaisesRegex(capture.CaptureError, 'BOUND'):
            client.public_identity(REPOSITORY, 42)
        self.assertEqual(len(provider.calls), 3)

    def test_time_reserve_and_slow_final_proof_use_same_absolute_deadline(self):
        clock = [100.0]
        with mock.patch.object(capture.time, 'monotonic', side_effect=lambda: clock[0]):
            client, provider = self.client()
            self.assertEqual(client.deadline, 340)
            client.deadline = clock[0] + 45
            with self.assertRaisesRegex(capture.CaptureError, 'BOUND'):
                client.get(client.prefix + '/issues')
            original = provider.open
            def slow(request, timeout):
                response = original(request, timeout)
                clock[0] += 16
                return response
            with mock.patch.object(provider, 'open', side_effect=slow):
                with self.assertRaisesRegex(capture.CaptureError, 'BOUND'):
                    client.public_identity(REPOSITORY, 42)
            self.assertEqual(client.deadline, 145)
            self.assertEqual(len(provider.calls), 3)
            self.assertEqual(provider.calls[-1][1], 13)

    def test_total_byte_reserve_and_individual_response_caps_are_not_increased(self):
        client, provider = self.client()
        self.assertEqual(capture.FINAL_PROOF_BYTES, 2 * 1024 * 1024 + 16384)
        client.bytes = capture.MAX_TOTAL - capture.FINAL_PROOF_BYTES
        with self.assertRaisesRegex(capture.CaptureError, 'BOUND'):
            client.get(client.prefix + '/issues')
        self.assertEqual(provider.calls, [])
        client.public_identity(REPOSITORY, 42)
        self.assertLessEqual(client.bytes, capture.MAX_TOTAL)
        client, provider = self.client()
        response = Response(b'x' * (capture.MAX_GIT_RESPONSE + 1), client.git_origin + 'info/refs?service=git-upload-pack',
            'application/x-git-upload-pack-advertisement', length=False)
        with mock.patch.object(provider, 'open', return_value=response), self.assertRaisesRegex(capture.CaptureError, 'BOUND'):
            client.public_identity(REPOSITORY, 42)
        self.assertEqual(client.bytes, capture.MAX_GIT_RESPONSE + 1)
        client, provider = self.client()
        response = Response(b'', 'https://api.github.com' + client.prefix)
        response.headers['Content-Length'] = str(capture.MAX_RESPONSE + 1)
        with mock.patch.object(provider, 'open', return_value=response), self.assertRaisesRegex(capture.CaptureError, 'BOUND'):
            client.get(client.prefix)
        self.assertEqual(client.bytes, 0)

    def test_actual_before_and_after_public_flip_and_source_drift_leave_no_output(self):
        for variant in ('private-before', 'private-after', 'wrong-source'):
            identities = [{**IDENTITY, 'private': variant == 'private-before'},
                          {**IDENTITY, 'private': variant == 'private-after'}]
            provider = Provider(identities=identities, wrong_source=variant == 'wrong-source')
            with self.subTest(variant=variant), TemporaryDirectory() as directory:
                with self.assertRaises(capture.CaptureError):
                    self.collect(capture, provider, directory)
                runner = Path(directory) / 'runner'
                self.assertEqual([p.name for p in runner.iterdir()], ['outputs'])
                self.assertEqual((runner / 'outputs').read_bytes(), b'')
                if variant == 'private-before':
                    self.assertEqual(len(provider.calls), 3)

    def test_success_fences_inventories_and_keeps_release_ref_assets_anonymous(self):
        provider = Provider()
        with TemporaryDirectory() as directory:
            files, receipt = self.collect(capture, provider, directory)
        self.assertEqual(receipt['public_admission'], 'unauthenticated-before-and-after')
        self.assertEqual(receipt['requests'], len(provider.calls))
        self.assertEqual(receipt['source_commit'], SOURCE)
        paths = [urlsplit(r.full_url).path for r, _ in provider.calls]
        self.assertEqual(paths[:3], ['/' + REPOSITORY + '.git/info/refs', '/' + REPOSITORY + '.git/git-upload-pack', '/repos/' + REPOSITORY])
        self.assertEqual(paths[-3:], paths[:3])
        for request, _ in provider.calls:
            path = urlsplit(request.full_url).path
            headers = {k.lower(): v for k, v in request.header_items()}
            if urlsplit(request.full_url).netloc == 'github.com' or '/releases' in path or '/git/' in path:
                self.assertNotIn('authorization', headers)
            else:
                self.assertEqual(headers.get('authorization'), 'Bearer SYNTHETIC_TEST_TOKEN')
        self.assertEqual(json.loads(files['release-provider.json'])['releases']['status'], 'complete')

    def test_exhausted_public_release_quota_retains_typed_unavailable_evidence(self):
        with TemporaryDirectory() as directory:
            files, receipt = self.collect(capture, Provider(release_failure=True), directory)
        releases = json.loads(files['release-provider.json'])['releases']
        self.assertEqual(releases['status'], 'unavailable')
        self.assertEqual(releases['records'], [])
        self.assertEqual(receipt['inventories']['releases']['outcome'], 'rate_limited')
        self.assertEqual(json.loads(files['work-provider.json'])['inventories']['issues']['outcome'], 'complete')

    def test_raw_git_error_text_never_reaches_cli_or_handoff(self):
        provider = Provider(advertisement=packet('ERR https://provider.example/?token=ghp_NONSECRET_SENTINEL\n') + b'0000')
        with TemporaryDirectory() as directory:
            root = Path(directory); checkout = root / 'checkout'; runner = root / 'runner'
            checkout.mkdir(); runner.mkdir()
            args = SimpleNamespace(repository=REPOSITORY, repository_id=42, source_commit=SOURCE,
                repository_root=str(checkout), runner_temp=str(runner), sources='work', maximum_pages=3,
                maximum_work_records=256, maximum_age_seconds=86400, include_titles=False, github_output='')
            stderr, stdout = io.StringIO(), io.StringIO()
            with mock.patch.object(capture, 'parser') as parser, mock.patch.object(capture, 'build_opener', return_value=provider), \
                    contextlib.redirect_stderr(stderr), contextlib.redirect_stdout(stdout):
                parser.return_value.parse_args.return_value = args
                self.assertEqual(capture.main(), 3)
            self.assertEqual(stderr.getvalue(), 'GitHub source capture denied (PUBLIC_ADMISSION); no usable source handoff was produced.\n')
            self.assertEqual(stdout.getvalue(), '')
            self.assertEqual(list(runner.iterdir()), [])

    def test_unchanged_inventory_and_plan_bytes_match_actual_base_capture(self):
        fixture = json.loads((Path(__file__).parent / 'fixtures/github-public-proof/base-1bc-capture.json').read_bytes())
        with TemporaryDirectory() as directory:
            new_files, new_receipt = self.collect(capture, Provider(), directory)
        self.assertEqual({name: hashlib.sha256(raw).hexdigest() for name, raw in new_files.items()},
                         fixture['source_files_sha256'])
        old_receipt = fixture['producer_receipt']
        self.assertEqual(new_receipt['requests'], old_receipt['requests'] + 4)
        self.assertEqual(new_receipt['capture_sha256'], hashlib.sha256(SCRIPT.read_bytes()).hexdigest())
        # Same synthetic provider/clock: only four added Git requests and the
        # script's existing self-checksum differ from the immutable base proof.
        new_receipt['requests'] = old_receipt['requests']
        new_receipt['capture_sha256'] = old_receipt['capture_sha256']
        self.assertEqual(old_receipt, new_receipt)


if __name__ == '__main__':
    unittest.main()
