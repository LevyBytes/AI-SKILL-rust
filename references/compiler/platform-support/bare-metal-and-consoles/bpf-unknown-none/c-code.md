# `bpf*-unknown-none`: cross-compilation toolchains and C code

## Cross-compilation toolchains

BPF programs are always cross-compiled from a host (e.g.
`x86_64-unknown-linux-*`) for a BPF target (e.g. `bpfel-unknown-none`).

The endianness of a chosen BPF target needs to match the endianness of the BPF
VM host on which the program is supposed to run.

The architecture of the BPF VM host often has an impact on types that the BPF
programs should use. For example [kprobes](https://www.kernel.org/doc/html/v6.13/trace/kprobes.html), [fprobes](https://www.kernel.org/doc/html/v6.13/trace/fprobe.html) and
[uprobes](https://www.kernel.org/doc/html/v6.13/trace/uprobetracer.html) allow dynamic function tracing and lookup into host registers
through the [`pt_regs`](https://elixir.bootlin.com/linux/v6.12.6/source/arch/x86/include/uapi/asm/ptrace.h#L44) struct, which differs across architectures.

That difference is still not a concern of the compiler. Instead, it should be
handled by the developers. [Aya](https://aya-rs.dev) (the library for writing Linux BPF
programs and the main consumer of BPF targets in Rust) handles that by
providing the [`aya-ebpf-cty`](https://github.com/aya-rs/aya/tree/main/ebpf/aya-ebpf-cty) crate, with type aliases similar
to those provided by [`core:ffi`](../../../../core/ffi/ffi-module.md). [`aya-ebpf-cty`](https://github.com/aya-rs/aya/tree/main/ebpf/aya-ebpf-cty)
allows to specify the VM target through the `CARGO_CFG_BPF_TARGET_ARCH`
environment variable (e.g. `CARGO_CFG_BPF_TARGET_ARCH=aarch64`).

## C code

It's possible to link a Rust BPF project to bitcode or object files which are
built from C code with [clang](https://clang.llvm.org/). It can be done using a `rustc-link-lib`
instruction in `build.rs`. Example:

```rust,no_run
use std::{env, process::Command};

let out_dir = env::var("OUT_DIR").unwrap();
let c_module = "my_module.bpf.c";
let s = Command::new("clang")
    .arg("-I")
    .arg("src/")
    .arg("-O2")
    .arg("-emit-llvm")
    .arg("-target")
    .arg("bpf")
    .arg("-c")
    .arg("-g")
    .arg(c_module)
    .arg("-o")
    .arg(format!("{out_dir}/my_module.bpf.o"))
    .status()
    .unwrap();
assert!(s.success());
println!("cargo:rustc-link-search=native={out_dir}");
println!("cargo:rustc-link-lib=link-arg={out_dir}/my_module.bpf.o");
```

Source: [`bpf-unknown-none`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/bpf-unknown-none.html#cross-compilation-toolchains).
