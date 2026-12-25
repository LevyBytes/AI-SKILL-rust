# `std::process` module: how Windows splits arguments and runs batch files

## Windows argument splitting

On Unix systems arguments are passed to a new process as an array of strings,
but on Windows arguments are passed as a single commandline string and it is
up to the child process to parse it into an array. Therefore the parent and
child processes must agree on how the commandline string is encoded.

Most programs use the standard C run-time `argv`, which in practice results
in consistent argument handling. However, some programs have their own way of
parsing the commandline string. In these cases using [`arg`](command-struct/arg.md) or [`args`](command-struct/args.md) may
result in the child process seeing a different array of arguments than the
parent process intended.

Two ways of mitigating this are:

* Validate untrusted input so that only a safe subset is allowed.
* Use [`raw_arg`](../os/windows/process/command-ext-trait/arguments-raw-arg-and-force-quotes.md#raw_arg) to build a custom commandline. This bypasses the escaping
  rules used by [`arg`](command-struct/arg.md) so should be used with due caution.

`cmd.exe` and `.bat` files use non-standard argument parsing and are especially
vulnerable to malicious input as they may be used to run arbitrary shell
commands. Untrusted arguments should be restricted as much as possible.
For examples on handling this see [`raw_arg`](../os/windows/process/command-ext-trait/arguments-raw-arg-and-force-quotes.md#raw_arg).

#### Batch file special handling

On Windows, `Command` uses the Windows API function [`CreateProcessW`](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-createprocessw) to
spawn new processes. An undocumented feature of this function is that
when given a `.bat` file as the application to run, it will automatically
convert that into running `cmd.exe /c` with the batch file as the next argument.

For historical reasons Rust currently preserves this behavior when using
[`Command::new`](command-struct/new.md), and escapes the arguments according to `cmd.exe` rules.
Due to the complexity of `cmd.exe` argument handling, it might not be
possible to safely escape some special characters, and using them will result
in an error being returned at process spawn. The set of unescapeable
special characters might change between releases.

Also note that running batch scripts in this way may be removed in the
future and so should not be relied upon.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs).
