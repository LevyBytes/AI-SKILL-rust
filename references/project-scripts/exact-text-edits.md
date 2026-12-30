# Exact edits in several files with `apply_edits.py`

Use this script when one change touches several places and you know each old text exactly, such as a renamed function and its callers. It checks every edit first. When one does not fit, no file changes.

Write the edits to a JSON file outside the source tree:

```json
[
  {"file": "src/plan.rs", "old": "fn next_day(", "new": "fn next_workday("},
  {"file": "src/main.rs", "old": "next_day(", "new": "next_workday(", "count": 3},
  {"file": "src/lib.rs", "old": "mod plan;\n", "new": "mod plan;\nmod report;\n"}
]
```

Then apply them, with file names relative to `--root` or to the current folder. `<skill>` is where this skill's `SKILL.md` lies:

```sh
python <skill>/scripts/apply_edits.py edits.json --root kaizen_planner
```

```text
src/plan.rs: line 14
src/main.rs: lines 8, 21, 40
src/lib.rs: line 3
applied: 3 edits in 3 files
```

`--check` says whether the edits fit and writes nothing. A `-` in place of the file name reads the edits from standard input.

## Rules

- `old` must occur exactly `count` times, and once when there is no `count`. Add surrounding lines until the text is unique instead of raising the count without looking.
- Edits apply in the order of the list. A later edit sees the result of an earlier one in the same file.
- A file keeps its line endings, its byte order mark and any bytes that are not UTF-8. Write `old` and `new` with `\n` even for a file with Windows line endings.
- A file outside the root folder is refused, and so is a read-only file.
- The line numbers in the report are those of the finished files.

## When an edit does not fit

The script names the edit and shows how the file differs, and exits with status 1:

```text
edit 1, src/plan.rs: old text not found; the closest place starts at line 14 and differs only in its spaces at line 15
    file: '        let day = start;'
    old:  '    let day = start;'
edit 2, src/main.rs: old text found 4 times instead of 3, on lines 8, 21, 33, 40
no file was changed: 2 of 3 edits do not fit
```

Correct the list and run it again; nothing has to be undone first. Status 2 means that the list itself cannot be used, for example because it is not valid JSON, or that a file could not be written; no file is changed then either.

## When something interrupts the writing

Each old file moves aside and is compared before the new one takes its name, so work that another program saves at the last moment is not overwritten. All old files are compared once more before they are deleted. Only what a program writes even later, into a file that it has kept open, is lost with the old file. When a file cannot be written, the files before it get their old text back. Status 3 means that this failed for a file, for example because someone changed it in between. The message names the file and the one beside it, ending in `.before`, that holds the old text. If the script itself is killed while it writes, look for such files too.

Some drives have no way to give a file a name without the risk of overwriting another file, such as the shared folders of some virtual machines. There the script says so and changes nothing.

The edits are plain text, not Rust syntax. Run [`rust_check.py`](check-rounds.md) afterwards to see whether the code still compiles and is formatted.
