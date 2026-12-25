# Linker-plugin-based LTO: enabling it and specifying the linker plugin

The `-C linker-plugin-lto` flag allows for deferring the LTO optimization
to the actual linking step, which in turn allows for performing
interprocedural optimizations across programming language boundaries if
all the object files being linked were created by LLVM-based toolchains
using the **same** LTO mode: either thin LTO or fat LTO.
The examples would be linking Rust code together with
Clang-compiled C/C++ code and LLVM Flang-compiled Fortran code.

## Usage

There are two main cases how linker-plugin-based LTO can be used:

 - compiling a Rust `staticlib` that is used as a C ABI dependency
 - compiling a Rust binary where `rustc` invokes the linker

In both cases, the Rust code must be compiled with `-C linker-plugin-lto`.
By default, this enables thin LTO, so any interoperable language code must
also be compiled in thin LTO mode. To use fat LTO with linker-plugin-based LTO,
the `rustc` compiler requires the additional `-C lto=fat` flag, and the
interoperable language must likewise be compiled in fat LTO mode. Note that
interoperable language must be compiled using the LLVM infrastructure
(see more details in [toolchain compability](toolchain-compatibility.md)).

The following table summarizes how to enable thin LTO and fat LTO in
different compilers:

| Compiler | Thin LTO         | Fat LTO        |
|:---------|-----------------:|---------------:|
| rustc    | -Clto=thin       | -Clto=fat      |
| clang    | -flto=thin       | -flto=full     |
| clang++  | -flto=thin       | -flto=full     |
| flang    | -flto=thin (WIP) | -flto=full     |

## Explicitly specifying the linker plugin to be used by `rustc`

If one wants to use a linker other than LLD, the LLVM linker plugin has to be
specified explicitly. Otherwise the linker cannot read the object files. The
path to the plugin is passed as an argument to the `-Clinker-plugin-lto`
option:

```bash
rustc -Clinker-plugin-lto="/path/to/LLVMgold.so" -L. -Copt-level=2 ./main.rs
```

Source: [`linker-plugin-lto`](https://doc.rust-lang.org/1.100.1/rustc/linker-plugin-lto.html).
