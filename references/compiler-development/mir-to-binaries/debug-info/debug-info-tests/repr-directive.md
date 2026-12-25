# Debug info tests: the `repr` directive and converting tests

> [!IMPORTANT]
> As of July 2026, this command is only supported by LLDB. GDB support is planned, but
> has not been implemented. It is unclear whether this directive will ever be suited for use with
> CDB.

In short, `$DEBUGGER-repr` commands are desugared to:

```
//@ $DEBUGGER-command:repr $VAR_NAME
//@ $DEBUGGER-check:$VAR_NAME ok
```

When the commands are passed to the debugger, our test framework intercepts `repr` pseudo-commands
and runs special logic on them, testing against data stored in
`tests/debuginfo/<test_name>/input/<debugger>_input/<target_group>.json`.

"Target groups" cover the set of targets where we cannot guarantee identical output.
Those targets are defined by the
 [`Target` enum in `common.py`](https://github.com/rust-lang/rust/blob/bf9944f0b8006b152ef4d5f408ae75a0dde3d044/src/etc/lldb_batchmode/common.py#L54).
As of  Jul 2026, this list includes `non_windows`, `windows_gnu`, and `windows_msvc`.
It is intentionally kept as short as possible,
since each target is a new set of test data that must be updated when changes are made.
There is still not a perfect solution for how tests can be
`--bless`-ed by contributors who do not have access to all of the targets.

The input data can be automatically updated for expected changes by adding `--bless` to the test
invocation (e.g. `./x test tests/debuginfo/basic-types/main.rs --bless`).
`--bless` updates the in-memory representation, tests against it,
and if no errors occur, saves the data back to the target file (or creates a new file if necessary).

The schema of the input data is defined by the classes in
[`common.py`](https://github.com/rust-lang/rust/blob/be3d26db984c6f96335faca1f254dc04873cb1c1/src/etc/lldb_batchmode/common.py).
The top-level container is `TargetData`.
This schema is identical for all debuggers.

## Converting existing tests

Nearly any time a variable is tested, the `repr` directive should be preferred over `command` +
`check`.
As of  Jul 2026, only a single test has been converted over, but more will follow as
part of the test rewrite mentioned above.
Thankfully, the conversion process is fairly easy.
For a given check:

```
//@ lldb-command:v foo
//@ lldb-check:<foo output>
```

The equivalent `repr` test is:

```
//@ lldb-repr:foo
```

Once all `command` + `checks` are converted to `repr`, run the tests with the `--bless` option.
If you have access to additional targets, `--bless` the data for the remainder of the target groups
as well (e.g. if you are on a Windows machine, bless once for `x86_64-pc-windows-msvc`, once for
`x86_64-pc-windows-gnu`, and use WSL to bless for `x86_64-unknown-linux-gnu`).

Source: [`testing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/testing.md#the-repr-directive).
