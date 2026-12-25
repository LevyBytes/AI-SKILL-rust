# `ExitCode`: `exit_process`

```rust
pub fn exit_process(self) -> !
```

`impl ExitCode`. Nightly-only: `exitcode_exit_method`.

Exit the current process with the given `ExitCode`.

Note that this has the same caveats as [`process::exit()`](../exit-function.md), namely that this function
terminates the process immediately, so no destructors on the current stack or any other
thread's stack will be run. Also see those docs for some important notes on interop with C
code. If a clean shutdown is needed, it is recommended to simply return this ExitCode from
the `main` function, as demonstrated in the [type documentation](exit-code-struct.md#examples).

## Differences from `process::exit()`

`process::exit()` accepts any `i32` value as the exit code for the process; however, there
are platforms that only use a subset of that value (see [`process::exit` platform-specific
behavior](../exit-function.md#platform-specific-behavior)). `ExitCode` exists because of this; only
`ExitCode`s that are supported by a majority of our platforms can be created, so those
problems don't exist (as much) with this method.

## Examples

```rust
#![feature(exitcode_exit_method)]
# use std::process::ExitCode;
# use std::fmt;
# enum UhOhError { GenericProblem, Specific, WithCode { exit_code: ExitCode, _x: () } }
# impl fmt::Display for UhOhError {
#     fn fmt(&self, _: &mut fmt::Formatter<'_>) -> fmt::Result { unimplemented!() }
# }
// there's no way to gracefully recover from an UhOhError, so we just
// print a message and exit
fn handle_unrecoverable_error(err: UhOhError) -> ! {
    eprintln!("UH OH! {err}");
    let code = match err {
        UhOhError::GenericProblem => ExitCode::FAILURE,
        UhOhError::Specific => ExitCode::from(3),
        UhOhError::WithCode { exit_code, .. } => exit_code,
    };
    code.exit_process()
}
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L2269).
