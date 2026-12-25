# `--print sysroot`, `target-libdir` and `host-tuple`: the installed toolchain

## `sysroot`

Absolute path to the sysroot.

Example (with rustup and the stable toolchain):

```bash
$ rustc --print sysroot a.rs
/home/[REDACTED]/.rustup/toolchains/stable-x86_64-unknown-linux-gnu
```

## `target-libdir`

Path to the target libdir.

Example (with rustup and the stable toolchain):

```bash
$ rustc --print target-libdir a.rs
/home/[REDACTED]/.rustup/toolchains/beta-x86_64-unknown-linux-gnu/lib/rustlib/x86_64-unknown-linux-gnu/lib
```

## `host-tuple`

The target-tuple string of the host compiler.

Example:

```bash
$ rustc --print host-tuple a.rs
x86_64-unknown-linux-gnu
```

Example with the `--target` flag:

```bash
$ rustc --print host-tuple --target "armv7-unknown-linux-gnueabihf" a.rs
x86_64-unknown-linux-gnu
```

Source: [`print-options`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments/print-options.html#sysroot).
