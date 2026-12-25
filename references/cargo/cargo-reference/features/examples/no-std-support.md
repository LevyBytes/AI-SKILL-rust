# `no_std` support through a `std` feature

Some packages want to support both [`no_std`](../../../../language/names/preludes/extern-prelude-and-no-std.md#the-no_std-attribute) and `std` environments. This is
useful for supporting embedded and resource-constrained platforms, but still
allowing extended capabilities for platforms that support the full standard
library.

The [`wasm-bindgen`](https://crates.io/crates/wasm-bindgen) package defines a [`std` feature](https://github.com/rustwasm/wasm-bindgen/blob/0.2.69/Cargo.toml#L25) that
is [enabled by default](https://github.com/rustwasm/wasm-bindgen/blob/0.2.69/Cargo.toml#L23). At the top of the library, it
[unconditionally enables the `no_std` attribute](https://github.com/rustwasm/wasm-bindgen/blob/0.2.69/src/lib.rs#L8). This
ensures that `std` and the [`std` prelude](../../../../std/prelude-module.md) are not automatically in scope.
Then, in various places in the code ([example1](https://github.com/rustwasm/wasm-bindgen/blob/0.2.69/src/lib.rs#L270-L273),
[example2](https://github.com/rustwasm/wasm-bindgen/blob/0.2.69/src/lib.rs#L67-L75)), it uses `#[cfg(feature = "std")]` attributes
to conditionally enable extra functionality that requires `std`.

Source: [`features-examples`](https://doc.rust-lang.org/1.100.1/cargo/reference/features-examples.html#no_std-support).
