# `Command`: `args`

```rust
pub fn args<I, S>(&mut self, args: I) -> &mut Command
where
    I: IntoIterator<Item = S>,
    S: AsRef<OsStr>,
```

`impl Command`. Stable since 1.0.0.

Adds multiple arguments to pass to the program.

To pass a single argument see [`arg`](arg.md).

Note that the arguments are not passed through a shell, but given
literally to the program. This means that shell syntax like quotes,
escaped characters, word splitting, glob patterns, variable substitution, etc.
have no effect.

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
    .args(["-l", "-a"])
    .spawn()
    .expect("ls command should start");
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L795).
