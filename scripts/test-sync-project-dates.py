import argparse
import importlib.util
import pathlib
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('sync', pathlib.Path(__file__).with_name('sync-project-dates.py'))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


def issue(n=8, title='[ELP-001] Test', start='2026-12-14', end='2026-12-18'):
    return dict(number=n, title=title, body=f'<!-- elp-estimate:start -->\n- Estimated start: {start}\n- Estimated target: {end}\n<!-- elp-estimate:end -->')


def board():
    return dict(id='P', fields=dict(nodes=[
        dict(id='S', name='Start date', dataType='DATE'),
        dict(id='T', name='Target date', dataType='DATE'),
        dict(id='I', name='Sprint', dataType='ITERATION', configuration=dict(iterations=[
            dict(id='I1', startDate='2026-12-14', duration=14)], completedIterations=[]))]))


def item(n=8, values=(), repo=sync.REPO, archived=False):
    return dict(id=f'item{n}', isArchived=archived,
                content=dict(number=n, repository=dict(nameWithOwner=repo)),
                fieldValues=dict(pageInfo=dict(hasNextPage=False), nodes=[
                    dict(field=dict(id=fid), **{kind: value}) for fid,kind,value in values]))


VALUES = [('S','date','2026-12-14'),('T','date','2026-12-18'),('I','iterationId','I1')]
ARGS = argparse.Namespace(start_field='Start date', target_field='Target date', iteration_field='Sprint', overwrite=False)


def apply_args(before, issues=None):
    digest = sync.approval_digest(issues or [issue()], *before, ARGS)
    return ['sync', '--apply', '--approve-plan', digest]


class PlanTests(unittest.TestCase):
    def test_missing_item(self):
        result = sync.plan([issue()], board(), [], ARGS)
        self.assertIsNone(result[0][1])
        self.assertEqual(result[0][2], [('S','date','2026-12-14'),('T','date','2026-12-18'),('I','iteration-id','I1')])

    def test_idempotent(self):
        self.assertEqual(sync.plan([issue()], board(), [item(values=VALUES)], ARGS)[0][2], [])

    def test_epic_not_assigned_sprint(self):
        self.assertEqual(len(sync.plan([issue(title='[EPIC-01] Test')], board(), [], ARGS)[0][2]), 2)

    def test_conflict_blocks_entire_plan(self):
        with self.assertRaisesRegex(ValueError, 'Conflicting existing'):
            sync.plan([issue()], board(), [item(values=[('S','date','2026-12-15')])], ARGS)

    def test_unrelated_repo_ignored(self):
        self.assertIsNone(sync.plan([issue()], board(), [item(repo='Other/engineering-lifecycle')], ARGS)[0][1])

    def test_duplicate_item_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Duplicate project item'):
            sync.plan([issue()], board(), [item(), item()], ARGS)

    def test_archived_item_rejected(self):
        with self.assertRaisesRegex(ValueError, 'archived'):
            sync.plan([issue()], board(), [item(archived=True)], ARGS)

    def test_missing_iteration_rejected(self):
        with self.assertRaisesRegex(ValueError, 'No unique configured iteration'):
            sync.plan([issue(start='2027-01-01',end='2027-01-02')], board(), [], ARGS)

    def test_reversed_dates(self):
        with self.assertRaisesRegex(ValueError, 'reversed dates'):
            sync.parse_issue(issue(end='2026-12-13'))

    def test_missing_block(self):
        with self.assertRaisesRegex(ValueError, 'one estimate block'):
            sync.parse_issue(dict(number=8,body='no schedule'))

    def test_dry_run_no_writes(self):
        with patch('sys.argv',['sync']), patch.object(sync,'gh',return_value=[issue()]) as gh, patch.object(sync,'project',return_value=(board(),[])), patch.object(sync.subprocess,'run') as run:
            sync.main()
            self.assertEqual(gh.call_count,1)
            run.assert_not_called()

    def test_apply_and_read_back(self):
        before = (board(), [item()])
        after = (board(), [item(values=VALUES)])
        with patch('sys.argv',apply_args(before)), patch.object(sync,'gh',return_value=[issue()]), patch.object(sync,'project',side_effect=[before,before,after]), patch.object(sync.subprocess,'run') as run:
            sync.main()
            self.assertEqual(run.call_count,3)
            for call in run.call_args_list:
                self.assertIn('item-edit',call.args[0])

    def test_changed_preflight_prevents_writes(self):
        before = (board(),[item()]); after = (board(),[item(values=VALUES)])
        with patch('sys.argv',apply_args(before)), patch.object(sync,'gh',return_value=[issue()]), patch.object(sync,'project',side_effect=[before,after]), patch.object(sync.subprocess,'run') as run:
            with self.assertRaisesRegex(sync.SyncError,'changed since preflight'):
                sync.main()
            run.assert_not_called()

    def test_read_back_mismatch(self):
        before = (board(),[item()])
        with patch('sys.argv',apply_args(before)), patch.object(sync,'gh',return_value=[issue()]), patch.object(sync,'project',side_effect=[before,before,before]), patch.object(sync.subprocess,'run'):
            with self.assertRaisesRegex(sync.SyncError,'Read-back mismatch'):
                sync.main()

    def test_apply_without_approval_rejected(self):
        with patch('sys.argv',['sync','--apply']), patch.object(sync,'gh') as gh:
            with self.assertRaisesRegex(sync.SyncError,'requires --approve-plan'):
                sync.main()
            gh.assert_not_called()

    def test_wrong_digest_prevents_writes(self):
        before = (board(),[item()])
        with patch('sys.argv',['sync','--apply','--approve-plan','wrong']), patch.object(sync,'gh',return_value=[issue()]), patch.object(sync,'project',return_value=before), patch.object(sync.subprocess,'run') as run:
            with self.assertRaisesRegex(sync.SyncError,'Approved plan no longer matches'):
                sync.main()
            run.assert_not_called()

    def test_changed_issues_prevents_writes(self):
        before = (board(),[item()])
        with patch('sys.argv',apply_args(before)), patch.object(sync,'gh',side_effect=[[issue()],[issue(end='2026-12-19')]]), patch.object(sync,'project',return_value=before), patch.object(sync.subprocess,'run') as run:
            with self.assertRaisesRegex(sync.SyncError,'Issue estimates changed'):
                sync.main()
            run.assert_not_called()

    def test_digest_binds_overwrite_and_board(self):
        before = (board(),[item()]); original = sync.approval_digest([issue()], *before, ARGS)
        overwrite = argparse.Namespace(**{**vars(ARGS), 'overwrite': True})
        self.assertNotEqual(original, sync.approval_digest([issue()], *before, overwrite))
        self.assertNotEqual(original, sync.approval_digest([issue()], board(), [], ARGS))

    def test_gh_fixed_host_and_timeout(self):
        from types import SimpleNamespace
        with patch.object(sync.subprocess,'run',return_value=SimpleNamespace(stdout='{}')) as run:
            sync.gh('api')
            self.assertEqual(run.call_args.kwargs['env']['GH_HOST'], 'github.com')
            self.assertEqual(run.call_args.kwargs['timeout'],60)

    def test_cli_error_redacted(self):
        import subprocess
        with patch.object(sync.subprocess,'run',side_effect=subprocess.CalledProcessError(1,['gh','secret'],stderr='secret')):
            with self.assertRaisesRegex(sync.SyncError,'^GitHub CLI request failed; check authentication and permissions$'):
                sync.gh('api')


if __name__ == '__main__':
    unittest.main()
