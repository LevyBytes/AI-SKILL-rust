# `std::os::unix::process::CommandExt`: `chroot`

```rust
fn chroot<P: AsRef<Path>>(&mut self, dir: P) -> &mut Command
```

Required. Nightly-only: `process_chroot`.

Set the root of the child process. This calls `chroot` in the child process before executing
the command.

This happens before changing to the directory specified with
[`process::Command::current_dir`](../../../../process/command-struct/current-dir-and-get-current-dir.md#current_dir), and that directory will be relative to the new root.

If no directory has been specified with [`process::Command::current_dir`](../../../../process/command-struct/current-dir-and-get-current-dir.md#current_dir), this will set the
directory to `/`, to avoid leaving the current directory outside the chroot. (This is an
intentional difference from the underlying `chroot` system call.)

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L217).
