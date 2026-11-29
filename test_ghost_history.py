import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ghost


class TestHistoryEvidence(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.history = Path(directory.name) / '.zsh_history'
        self.now = 2000000000
        self.old = self.now - 120 * ghost.SECONDS_IN_A_DAY
        self.metadata = {
            'dated': {'install_time': self.old, 'size': 10},
            'unknown': {'install_time': 0, 'size': 20},
        }
        for mock in (patch.object(ghost.time, 'time', return_value=self.now),
                     patch.object(ghost, 'get_cellar_path', return_value=directory.name)):
            mock.start()
            self.addCleanup(mock.stop)

    def scan(self):
        return ghost.analyze_ghosts(list(self.metadata), self.metadata, self.history)

    def test_missing_empty_and_unreadable_history(self):
        for kind in ('missing', 'empty', 'directory'):
            with self.subTest(kind=kind):
                if kind == 'empty':
                    self.history.touch()
                elif kind == 'directory':
                    self.history.unlink()
                    self.history.mkdir()
                ghosts, coverage = self.scan()
                self.assertEqual(coverage, 'unavailable')
                self.assertEqual([(g['name'], g['activity_source']) for g in ghosts],
                                 [('dated', 'install_time')])

    def test_mixed_history_and_continuation(self):
        self.history.write_text(f': {self.old}:0;echo continued\\\nunknown\ndated --version\n')
        os.utime(self.history, (self.now, self.now))
        ghosts, coverage = self.scan()
        self.assertEqual(coverage, 'partial')
        self.assertEqual([(g['name'], g['activity_source']) for g in ghosts],
                         [('unknown', 'command_time')])

    def test_zero_timestamp_uses_history_file_date(self):
        self.history.write_text(': 0:0;dated --version\n')
        os.utime(self.history, (self.now, self.now))
        self.assertEqual(self.scan(), ([], 'undated'))

    def test_merged_history_uses_latest_timestamp(self):
        self.history.write_text(f': {self.now}:0;dated\n: {self.old}:0;dated\n')
        self.assertEqual(self.scan(), ([], 'dated'))

    def test_json_scan_warns_separately_and_labels_estimate(self):
        self.history.write_text('unknown --version\n')
        os.utime(self.history, (self.old, self.old))
        out, err = io.StringIO(), io.StringIO()
        with patch.dict(os.environ, {'HOME': str(self.history.parent)}), \
             patch.object(ghost, 'get_installed_leaves', return_value=list(self.metadata)), \
             patch.object(ghost, 'get_packages_metadata', return_value=self.metadata), \
             patch.object(ghost.sys, 'argv', ['brew-ghost', '--json']), \
             contextlib.redirect_stdout(out), contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as exit_:
            ghost.main()
        self.assertEqual(exit_.exception.code, 0)
        self.assertIn('timestamp', err.getvalue())
        self.assertEqual([(g['name'], g['activity_source']) for g in json.loads(out.getvalue())],
                         [('unknown', 'history_mtime'), ('dated', 'install_time')])
