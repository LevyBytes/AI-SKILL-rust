# `bpf*-unknown-none`: building the target, Rust programs and the panic handler

You can build Rust with support for BPF targets by adding them to the `target`
list in `config.toml`:

```toml
[build]
target = ["bpfeb-unknown-none", "bpfel-unknown-none"]
```

## Building Rust programs

[No pre-compiled artifacts: build Rust with the target enabled, or `core` with `build-std`](../../apple/x86-64h-apple-darwin.md#building-rust-programs).

Building the BPF target requires specifying it explicitly. Users can either
add it to the `target` list in `config.toml`:

```toml
[build]
target = ["bpfel-unknown-none"]
```

Or specify it directly in the `cargo build` invocation:

```console
cargo +nightly build -Z build-std=core --target bpfel-unknown-none
```

BPF has its own debug info format called [BTF](https://www.kernel.org/doc/html/v6.13/bpf/btf.html).

BPF targets use [bpf-linker](https://github.com/aya-rs/bpf-linker), an LLVM bitcode linker. In future, they may
migrate to the GNU flavor of linker, see the details in the [following issue]
[bpf-object-linking](https://github.com/rust-lang/rust/issues/135175).

## Error handling

There is no concept of stack unwinding in BPF, therefore BPF programs are
expected to handle errors in a recoverable manner. Therefore most BPF programs
written in Rust use the following panic handler implementation:

```rust,ignore (a panic handler implementation specific to BPF targets)
#[cfg(not(test))]
#[panic_handler]
fn panic(_info: &core::panic::PanicInfo) -> ! {
    loop {}
}
```

Infinite loops are forbidden by the BPF verifier. Therefore, if the program
contains any code which can panic, the BPF VM refuses to load it.

Source: [`bpf-unknown-none`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/bpf-unknown-none.html#building-the-target).
