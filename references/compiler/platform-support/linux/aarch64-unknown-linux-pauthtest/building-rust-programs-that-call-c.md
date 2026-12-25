# `aarch64-unknown-linux-pauthtest`: Building Rust programs, and the Rust side of the pointer authentication example

Rust does not currently ship precompiled artifacts for this target. Programs
must be built using a locally compiled Rust toolchain, with
`aarch64-unknown-linux-pauthtest` target enabled.

For a comprehensive example of how to interact between C and Rust programs
within the testing framework please consult
`<rust_root>/tests/run-make/pauth-quicksort-c-driver/rmake.rs`, the test builds
a C executable linked against Rust library.
`<rust_root>/tests/run-make/pauth-quicksort-rust-driver/rmake.rs` shows how to
link a Rust program against a library compiled from a C source file.

## Minimal standalone Rust and C interoperability example

A minimal standalone example demonstrating Rust and C interoperability on the
`aarch64-unknown-linux-pauthtest` target is listed below.

* Project structure

```text
rust_c_indirect/
  ┣━ Cargo.toml
  ┣━ build.rs
  ┣━ src/
  ┃  ┗━ main.rs
  ┣━ c_src/
  ┃  ┗━ plugin.c
  ┗━ target/
```

* `Cargo.toml`

```toml
[package]
name = "rust_c_indirect"
edition = "2024"
build = "build.rs"
```

* `build.rs`

```rust, ignore (platform-specific)
use std::env;
use std::path::Path;
use std::process::Command;

fn main() {
    println!("cargo:rerun-if-changed=c_src/plugin.c");

    let clang = "<path_to>/aarch64-unknown-linux-pauthtest-clang";

    let out_dir = env::var("OUT_DIR").unwrap();
    let lib_path = Path::new(&out_dir).join("libplugin.so");
    let c_src = "c_src/plugin.c";

    let status = Command::new(clang)
        .args(["-shared", "-fPIC", c_src])
        .arg("-o")
        .arg(&lib_path)
        .status()
        .unwrap_or_else(|_| panic!("failed to build shared library"));
    assert!(status.success(), "failed to build shared library");

    println!("cargo:rustc-link-arg=-Wl,--dynamic-linker=<toolchain_root>/aarch64-linux-pauthtest/usr/lib/libc.so");
    println!("cargo:rustc-link-arg=-Wl,-rpath,<toolchain_root>/aarch64-linux-pauthtest/usr/lib");
    println!("cargo:rustc-link-search=native={}", out_dir);
    println!("cargo:rustc-link-lib=dylib=plugin");
}

```

* `src/main.rs`

```rust, ignore (platform-specific)
use std::ptr;
use std::os::raw::c_int;

unsafe extern "C" {
    fn add(a: c_int, b: c_int) -> c_int;
}

static OP: unsafe extern "C" fn(c_int, c_int) -> c_int = add;

fn main() {
    let a = 10;
    let b = 32;

    let op = unsafe { ptr::read_volatile(&raw const OP) };
    let result = unsafe { op(a, b) };

    println!("Result: {}", result);
}
```

Source: [`aarch64-unknown-linux-pauthtest`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/aarch64-unknown-linux-pauthtest.html#building-rust-programs).
