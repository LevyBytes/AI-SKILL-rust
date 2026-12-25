# `bpf*-unknown-none`: testing on the host

BPF bytecode needs to be executed on a BPF virtual machine, like the one
provided by the Linux kernel or one of the user-space implementations like
[rbpf](https://github.com/qmonnet/rbpf). None of them support running Rust `#[test]` functions. One of the
reasons is the lack of support for panicking.

Therefore, unit tests need to run on the host system. That requirement can be
enforced by the following conditional check:

```rust
#[cfg(all(not(target_arch = "bpf"), test))]
mod test {}
```

Source: [`bpf-unknown-none`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/bpf-unknown-none.html#testing).
