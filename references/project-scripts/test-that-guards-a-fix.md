# Show that a test guards a fix with `revert_check.py`

A test written after a fix proves something only when it fails without that fix. This script takes the fix out, runs the test, puts the files back byte for byte, and runs the test again.

Describe how to take the fix out, in the form that [`apply_edits.py`](exact-text-edits.md) uses. `old` is the fixed text that stands in the file now, and `new` is the text without the fix:

```json
[{"file": "src/plan.rs", "old": "if day.is_holiday() || day.is_weekend() {", "new": "if day.is_weekend() {"}]
```

Save that list as a file and start the script in the project's folder, or add `--project` with the folder's name. Put the folder of this skill's `SKILL.md` in place of `<skill>`:

```sh
python <skill>/scripts/revert_check.py undo.json -p planner --filter skips_holidays
```

```text
put back: src/plan.rs
without the fix: failed (plan::tests::skips_holidays)
thread 'plan::tests::skips_holidays' panicked at src/plan.rs:88:9:
assertion `left == right` failed
with the fix:    passed (1 test)
logs: /home/me/kaizen_planner/target/revert-check/20261225-114500-4312
RESULT: the test guards the fix
```

## Results

| Exit status | Meaning |
| --- | --- |
| 0 | The test failed without the fix and passed with it. |
| 1 | The test passed without the fix, or failed with it. It does not guard the fix. |
| 2 | No answer: the edits do not fit, the code or a doctest does not compile, no test matched, a test program or its runner could not be started, or cargo did not compile a changed `.rs` file. |

Code that does not compile proves nothing about the test, so write `new` as the code that stood there before the fix, not as a deletion that breaks the build. Read the failure the script prints, too: the test should fail because of the missing fix and not for another reason.

The options for packages, features, targets, `--lib`, `--test`, `--timeout` and `--wsl` are those of [`rust_check.py`](check-rounds.md).

## Your files are safe

- Copies of the files lie in the folder `.revert-check` of the workspace until the files are back in place. `cargo clean` does not touch it, Git ignores it, and it is gone when the check ends.
- If the script is cut off, for example by a crash or a closed terminal, `python <skill>/scripts/revert_check.py --restore` puts the files back. It needs no cargo, so it also works when the code without the fix has a broken `Cargo.toml`. Add the same `--project` and `--wsl` options as for the check. When only the script was ended, cargo or a test that it had started can still be running; end that first.
- One check at a time holds a workspace, from before the fix is taken out until both tests have ended. Another check and `--restore` are refused until then, also from the other side of Windows and WSL. A member that lies outside the workspace's folder is held too, with a `.revert-check` of its own.
- If you change one of the files during a run, the script leaves your change alone and keeps the text from before the check in `.revert-check/kept-...`. Delete `.revert-check` when you no longer need that text.

Do not build or edit the project while the script runs: until it prints `put back`, the code is without the fix. `rust_check.py` gives no result when a fix was out of the code while it ran.
