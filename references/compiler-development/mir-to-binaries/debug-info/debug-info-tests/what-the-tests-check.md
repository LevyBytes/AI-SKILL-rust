# Debug info tests: what they check

## Testing

> [!IMPORTANT]
> The debug info test suite is undergoing a substantial rewrite. This section will be filled out as
> the rewrite makes progress.
>
> Please see [this tracking issue](https://github.com/rust-lang/rust/issues/148483) for more information.

Debug info tests check a few important things:

* Are we outputting the information in the way we expect?
* Is what we output readable by the debugger?
* Do our visualizers work the way we expect?

The first question is typically answered by `tests/codegen-llvm`, but debug info generation is often
tested incidentally, rather than deliberately.
As of  Jul 2026, there is a much larger focus on the latter two questions,
and those will be covered in detail here.
The tests that answer those questions live in `tests/debuginfo`, which is executed by `compiletest`.

For much of the test suite's lifespan, debuggers were discovered automatically, and tests were
tests were comprised of `$DEBUGGER-command` and `$DEBUGGER-check` directives (i.e. raw string
comparisons) that checked variable printing, breakpoint locations, etc. Put bluntly, this system was
a nightmare and lead to a [litany of issues](https://github.com/rust-lang/rust/issues/134682).
To help remedy this:

1. [`tests/debuginfo` is now opt-in](https://github.com/rust-lang/rust/pull/159455) for GDB and LLDB.
2. a new directive was added: `$DEBUGGER-repr`.
   This directive dispatches to custom logic that polls
   the debugger for additional information that isn't visible in the printed output.
   It also automatically separates output by target,
   allowing the tests to be run on different platforms without conflicts.

Source: [`testing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/testing.md).
