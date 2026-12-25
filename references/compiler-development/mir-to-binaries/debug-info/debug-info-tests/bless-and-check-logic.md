# Debug info tests: `--bless` and the check logic

## Entry point and `--bless`

Upon encountering a `repr` pseudo-command, `lldb_batchmode.main` dispatches to
`check_$DEBUGGER.check()`.
If the `--bless` option was specified, the variable is converted from
the in-memory representation to our equivalent schema class.
This includes the variable's type,
visualizers, children, the children's types, etc.
Once inserted into `TargetData`,
the variable is tested against the data that was just saved to `TargetData`.

If no exception or errors occurred and the `--bless` option was specified, `INPUT_DATA` is written
to the appropriate file just before `lldb_batchmode` exits.
If errors occur, `INPUT_DATA` is simply discarded.

Currently, the `repr` pseudo-command is checked for directly.
GDB and LLDB both support creating custom CLI commands via Python code.
In the future, `repr` may be implemented as a CLI command for one or both debuggers.

## Check logic

`check_$DEBUGGER.check` converts the debugger's variable object into a `Variable` object and
compares the two.
If any mismatches are found, further processing is done to report errors in a more helpful manner.
This means that errors are encountered and reported immediately, which has a number of advantages.
Most importantly, since the debugger state has not changed since the failure, and we
still have access to the debugger's variable object, we can poll the debugger for more information
to provide more useful error messages.

For example, LLDB can be a bit coy when it comes to reporting errors that occur within
synthetic/summary provider calls.
This is especially true when running the command within another
command, as the tests do by calling `script import lldb_batchmode; lldb_batchmode.main()` and
executing commands in that context.

When we encounter an error, we can import the appropriate summary provider, pass the variable object
to it, and print the exception ourselves.
We can also inspect the synthetic provider class to make
sure it implements all the mandatory functions.

Errors *do not* immediately end the test.
This is especially important now that a `--bless` option has been added.
`--bless` updates all of the input data, so we need to print all of the errors so the reader can
make an informed decision about whether or not there are further changes that need to be made.
We absolutely do not want people accidentally blessing bad data
purely because the first error happened to be an expected change.

Errors are printed directly to `stdout` to appear as visible output from the `repr` pseudo command.
There are [several error helper functions](https://github.com/rust-lang/rust/blob/e7b595554e664e6bd281c8cf881093d6c71bc0e1/src/etc/lldb_batchmode/common.py#L35-L51)
to keep formatting consistent.

> [!NOTE]
> When LLDB is running a `script` command, it does not print the Python interpreter's `stderr`.
> If the interpreter exits with an exception, it will print that, but none of the rest of `stderr`.
> Instead, if we decide we want to print to `stderr`, we can use the debugger's by calling
> `lldb.debugger.GetErrorFileHandle` which returns a Python `io.TextIoWrapper`.

If no errors occurred for a given variable, `$VAR_NAME ok` is printed to `stdout` for `compiletest`
to match against.

Before `lldb_batchmode` exits, one last check is done to ensure that all the types and variables
that were present in `INPUT_DATA` have been checked against.
If this check fails, the script reports the untested types/variables and exits with an error code.

Source: [`testing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/testing.md#entry-point-and---bless).
