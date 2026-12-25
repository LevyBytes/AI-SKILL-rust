# Targets: cross-compiling to built-in targets

## Targets

`rustc` is a cross-compiler by default. This means that you can use any compiler to build for any
architecture. The list of *targets* are the possible architectures that you can build for. See
the [Platform Support](../platform-support/target-lists/what-the-tiers-mean.md) page for a detailed list of targets, or
Built-in Targets for instructions on how to view what is available for your version
of `rustc`.

To see all the options that you can set with a target, see the docs
[here](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_target/spec/struct.Target.html).

To compile to a particular target, use the `--target` flag:

```bash
$ rustc src/main.rs --target=wasm32-unknown-unknown
```

### Target Features

`x86`,  and `ARMv8` are two popular CPU architectures. Their instruction sets form a common baseline across most CPUs. However, some CPUs extend these with custom instruction sets, e.g. vector (`AVX`), bitwise manipulation (`BMI`) or cryptographic (`AES`).

Developers, who know on which CPUs their compiled code is going to run can choose to add (or remove) CPU specific instruction sets via the `-C target-feature=val` flag.

Please note, that this flag is generally considered as unsafe. More details can be found in [this section](target-feature-problems.md).

## Built-in Targets

`rustc` ships with the ability to compile to many targets automatically, we
call these "built-in" targets, and they generally correspond to targets that
the team is supporting directly. To see the list of built-in targets, you can
run `rustc --print target-list`.

Typically, a target needs a compiled copy of the Rust standard library to
work. If using [rustup](https://github.com/rust-lang/rustup), then check out the documentation on
[Cross-compilation](https://rust-lang.github.io/rustup/cross-compilation.html) on how to download a pre-built standard
library built by the official Rust distributions. Most targets will need a
system linker, and possibly other things.

Source: [`targets`](https://doc.rust-lang.org/1.100.1/rustc/targets/index.html), [`built-in`](https://doc.rust-lang.org/1.100.1/rustc/targets/built-in.html).
