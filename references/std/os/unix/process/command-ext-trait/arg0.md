# `std::os::unix::process::CommandExt`: `arg0`

```rust
fn arg0<S>(&mut self, arg: S) -> &mut Command
where
    S: AsRef<OsStr>,
```

Required. Stable since 1.45.0.

Set executable argument

Set the first process argument, `argv[0]`, to something other than the
default executable path.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L170).
