# `Command`: `arg`

```rust
pub fn arg<S: AsRef<OsStr>>(&mut self, arg: S) -> &mut Command
```

`impl Command`. Stable since 1.0.0.

Adds an argument to pass to the program.

Only one argument can be passed per use. So instead of:

```rust,no_run
# std::process::Command::new("sh")
.arg("-C /path/to/repo")
# ;
```

usage would be:

```rust,no_run
# std::process::Command::new("sh")
.arg("-C")
.arg("/path/to/repo")
# ;
```

To pass multiple arguments see [`args`](args.md).

Note that the argument is not passed through a shell, but given
literally to the program. This means that shell syntax like quotes,
escaped characters, word splitting, glob patterns, variable substitution,
etc. have no effect.

On Windows, use caution with untrusted inputs. Most applications use the
standard convention for decoding arguments passed to them. These are safe to
use with `arg`. However, some applications such as `cmd.exe` and `.bat` files
use a non-standard way of decoding arguments. They are therefore vulnerable
to malicious input.

In the case of `cmd.exe` this is especially important because a malicious
argument can potentially run arbitrary shell commands.

See [Windows argument splitting](../windows-argument-splitting.md#windows-argument-splitting) for more details
or [`raw_arg`](../../os/windows/process/command-ext-trait/arguments-raw-arg-and-force-quotes.md#raw_arg) for manually implementing non-standard argument encoding.

## Examples

```rust,no_run
use std::process::Command;

Command::new("ls")
    .arg("-l")
    .arg("-a")
    .spawn()
    .expect("ls command should start");
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L749).
