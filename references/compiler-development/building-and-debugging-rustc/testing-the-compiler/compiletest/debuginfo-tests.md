# Debuginfo tests: debugger commands, breakpoints and check lines

>[!IMPORTANT]
> As of [#159455](https://github.com/rust-lang/rust/pull/159455) These tests were made
> opt-in. For further context, see:
> [Stabilizing the state of the debuginfo test suite](https://github.com/rust-lang/compiler-team/issues/1012)

The tests in [`tests/debuginfo`](https://github.com/rust-lang/rust/tree/HEAD/tests/debuginfo) test how debuginfo is interpreted by the supported debuggers,
and confirm our visualizers still work as expected.
They build a program, launch a debugger, and issue commands to the debugger.
A single test can work with cdb, gdb, and lldb.

Most tests should have the `//@ compile-flags: -g` directive or something
similar to generate the appropriate debuginfo.

To set a breakpoint on a line, add a `// #break` comment on the line.

The debuginfo tests consist of a series of debugger commands along with
"check" lines which specify output that is expected from the debugger.

The commands are comments of the form `//@ $DEBUGGER-command:$COMMAND` where
`$DEBUGGER` is the debugger being used and `$COMMAND` is the debugger command to execute.

The debugger values can be:

- `cdb`
- `gdb`
- `lldb`

The command to check the output are of the form `//@ $DEBUGGER-check:$OUTPUT`
where `$OUTPUT` is the output to expect.

For example, the following will build the test, start the debugger, set a breakpoint,
launch the program, inspect a value, and check what the debugger prints:

```rust,ignore
//@ compile-flags: -g

//@ lldb-command: run
//@ lldb-command: print foo
//@ lldb-check: $0 = 123

fn main() {
    let foo = 123;
    b(); // #break
}

fn b() {}
```

Additionally, there is a special command, `//@ $DEBUGGER-repr:$VAR_NAME` intended to verify
variables (and their visualizers) with more granularity than can be achieved with simple string
comparison.
This directive should be preferred over the `-command`/`-check` whenever possible.

> [!NOTE]
> At time of writing (July 2026) this command is limited to LLDB, with an implementation coming soon
> for GDB. There are not firm plans to port the logic to CDB.

This command effectivly desugars into:

```
//@ $DEBUGGER-command:repr $VAR_NAME
//@ $DEBUGGER-check:$VAR_NAME ok
```

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#debuginfo-tests).
