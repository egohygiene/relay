# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT
"""Expose only fixed capture failure codes, never arbitrary exception text."""

import contextlib
import importlib.util
import io
from pathlib import Path
import subprocess
import sys
import unittest
from unittest import mock


SCRIPT = Path(__file__).resolve().parents[1] / "actions/repository-intelligence-github-sources/scripts/capture_github_sources.py"
SPEC = importlib.util.spec_from_file_location("capture_diagnostics", SCRIPT)
capture = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(capture)
GENERIC = "GitHub source capture denied; no usable source handoff was produced.\n"
CODES = ("INPUT", "PROVIDER", "BOUND", "PUBLIC_ADMISSION", "IDENTITY", "PATH", "SOURCE",
         "rate_limited", "access_denied", "provider_unavailable", "collection_failed")


class DiagnosticsTests(unittest.TestCase):
    def run_main(self, error=None):
        stderr, stdout = io.StringIO(), io.StringIO()
        with mock.patch.object(capture, "parser") as parser, \
                mock.patch.object(capture, "capture", side_effect=error) as collect, \
                contextlib.redirect_stderr(stderr), contextlib.redirect_stdout(stdout):
            result = capture.main()
        collect.assert_called_once_with(parser.return_value.parse_args.return_value)
        self.assertEqual(stdout.getvalue(), "")
        return result, stderr.getvalue()

    def test_exact_existing_failure_codes_are_public_and_keep_failure_exit(self):
        for code in CODES:
            with self.subTest(code=code):
                result, stderr = self.run_main(capture.CaptureError(code))
                self.assertEqual(result, 3)
                self.assertEqual(stderr, "GitHub source capture denied (" + code
                                 + "); no usable source handoff was produced.\n")

    def test_token_url_multiline_control_and_unknown_codes_remain_generic(self):
        for value in ("ghp_NONSECRET_TEST_SENTINEL", "github_pat_NONSECRET_TEST_SENTINEL",
                      "https://provider.example/private?token=NONSECRET_TEST_SENTINEL",
                      "SOURCE\nNONSECRET_TEST_SENTINEL", "BOUND\rNONSECRET_TEST_SENTINEL",
                      "INPUT\x00", "SOURCE\x1b[31m", "UNKNOWN", "complete", "source", ""):
            with self.subTest(value=value):
                self.assertEqual(self.run_main(capture.CaptureError(value)), (3, GENERIC))

    def test_nonstring_or_multiple_arguments_remain_generic(self):
        for arguments in ((), (None,), (123,), (["SOURCE"],), ({"code": "SOURCE"},),
                          ("SOURCE", "ghp_NONSECRET_TEST_SENTINEL")):
            with self.subTest(arguments=arguments):
                self.assertEqual(self.run_main(capture.CaptureError(*arguments)), (3, GENERIC))

    def test_unknown_exception_text_is_never_rendered(self):
        class UnrenderableError(Exception):
            def __str__(self):
                raise AssertionError("exception text must not be read")
        for error in (RuntimeError("ghp_NONSECRET_TEST_SENTINEL"), ValueError("SOURCE"),
                      UnrenderableError("https://provider.example/private")):
            with self.subTest(kind=type(error).__name__):
                self.assertEqual(self.run_main(error), (3, GENERIC))

    def test_subclasses_cannot_supply_or_render_a_code(self):
        class UnrenderableCode(str):
            def __str__(self):
                raise AssertionError("code text must not be read")
            def __eq__(self, other):
                raise AssertionError("code equality must not run")
            __hash__ = str.__hash__
        class UnrenderableCapture(capture.CaptureError):
            def __str__(self):
                raise AssertionError("exception text must not be read")
        for error in (capture.CaptureError(UnrenderableCode("SOURCE")), UnrenderableCapture("SOURCE")):
            with self.subTest(kind=type(error).__name__):
                self.assertEqual(self.run_main(error), (3, GENERIC))

    def test_safe_code_does_not_render_its_raw_cause_or_context(self):
        error = capture.CaptureError("SOURCE")
        error.__cause__ = RuntimeError("https://provider.example/?token=ghp_NONSECRET_TEST_SENTINEL")
        error.__context__ = ValueError("RAW_RESPONSE_HEADER_SENTINEL")
        result, stderr = self.run_main(error)
        self.assertEqual(result, 3)
        self.assertEqual(stderr, "GitHub source capture denied (SOURCE); no usable source handoff was produced.\n")

    def test_success_remains_zero_with_no_diagnostic(self):
        self.assertEqual(self.run_main(), (0, ""))

    def test_real_cli_invalid_input_has_only_safe_code_and_exit_three(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--repository",
            "https://provider.example/?token=ghp_NONSECRET_TEST_SENTINEL", "--repository-id", "1",
            "--source-commit", "a" * 40, "--repository-root", ".", "--runner-temp", "."],
            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=10, check=False)
        self.assertEqual(result.returncode, 3)
        self.assertEqual(result.stdout, b"")
        self.assertEqual(result.stderr, b"GitHub source capture denied (INPUT); no usable source handoff was produced.\n")


if __name__ == "__main__":
    unittest.main()
