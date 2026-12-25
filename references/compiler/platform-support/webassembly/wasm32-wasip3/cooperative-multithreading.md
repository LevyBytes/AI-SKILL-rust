# `wasm32-wasip3`: Testing Cooperative Multithreading

The [component model specification](https://github.com/webassembly/component-model) is in the process of adding intrinsics
to support cooperative multithreading in a component guest. These intrinsics can
be found in the [explainer](https://github.com/WebAssembly/component-model/blob/main/design/mvp/Explainer.md) and are all gated by the 🧵 emoji. Support for
cooperative multithreading is a work-in-progress and not yet complete, but the
adventurous can configure this target to go ahead and test things out.

The majority of changes necessary to get cooperative multithreading lie within
Rust's [wasi-libc dependency](https://github.com/webassembly/wasi-libc). This means that to test cooperative
multithreading a different build than the default wasi-libc needs to be used.
Starting with [wasi-sdk-34](https://github.com/WebAssembly/wasi-sdk/releases/tag/wasi-sdk-34) there is a temporary sysroot which contains support
for a wasip3 target that has multithreading enabled in wasi-libc. To test out
the `wasm32-wasip3` Rust target with threads your compilation needs to be
configured to use this sysroot.

An example of doing this is this program:

```rust
fn main() {
    std::thread::spawn(|| {
        println!("hi");
    })
    .join()
    .unwrap();
}
```

is compiled and run by default as:

```console
$ rustc foo.rs --target wasm32-wasip3
$ wasmtime foo.wasm

thread 'main' (1) panicked at library/std/src/thread/functions.rs:131:29:
failed to spawn thread: Os { code: 58, kind: Unsupported, message: "Not supported" }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
Error: failed to run main module `foo.wasm`

...
```

which shows that by default threads cannot be spawned. By configuring a custom
sysroot to be used, however:

```console
$ rustc foo.rs --target wasm32-wasip3 \
    -Clink-self-contained=n \
    -Clinker=$WASI_SDK_PATH/bin/wasm32-wasip3-clang \
    -Clink-arg=--sysroot=$WASI_SDK_PATH/share/wasi-sysroot/experimental-coop-threads \
    -Clink-arg=-Wl,--export=cabi_realloc
$ wasmtime -W component-model-threading foo.wasm
hi
```

Here `-Clink-self-contained=n` avoids the vendored files in the standard library
which come from a build of wasi-libc incompatible with cooperative
multithreading. The `-Clinker` flag changes to use `clang` to be able to pass a
custom `--sysroot` argument and follow its logic for startup objects. The
`--sysroot` flag then points to the experimental sysroot for coop threads and
`--export` is required right now as a minor workaround.

When compiling with Cargo you can use these environment variables:

```console
$ export CARGO_TARGET_WASM32_WASIP3_LINKER=$WASI_SDK_PATH/bin/wasm32-wasip3-clang
$ export CARGO_TARGET_WASM32_WASIP3_RUNNER='wasmtime -W component-model-threading'
$ export CARGO_TARGET_WASM32_WASIP3_RUSTFLAGS="\
    -Clink-self-contained=n \
    -Clink-arg=--sysroot=$WASI_SDK_PATH/share/wasi-sysroot/experimental-coop-threads \
    -Clink-arg=-Wl,--export=cabi_realloc"
$ cargo run --target wasm32-wasip3
hi
```

Standard synchronization primitives in `std::thread` and `std::sync` should all
work on this target with cooperative multithreading. Should you run into any
issues please don't hesitate to file an issue and cc the target maintainers.

Note that it is currently intended that by the end of 2026 this support will all
be enabled by default and this section of the documentation will be deleted
since working with threads should "just work".

Source: [`wasm32-wasip3`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/wasm32-wasip3.html#testing-cooperative-multithreading).
