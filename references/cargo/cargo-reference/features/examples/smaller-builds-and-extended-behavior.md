# Features examples: minimizing build times and file sizes, and extending behavior

## Features Examples

The following illustrates some real-world examples of features in action.

## Minimizing build times and file sizes

Some packages use features so that if the features are not enabled, it reduces
the size of the crate and reduces compile time. Some examples are:

* [`syn`](https://crates.io/crates/syn) is a popular crate for parsing Rust code. Since it is so popular, it
  is helpful to reduce compile times since it affects so many projects. It has
  a [clearly documented list](https://docs.rs/syn/1.0.54/syn/#optional-features) of features which can be used to
  minimize the amount of code it contains.
* [`regex`](https://crates.io/crates/regex) has a [several features](https://github.com/rust-lang/regex/blob/1.4.2/Cargo.toml#L33-L101) that are [well
  documented](https://docs.rs/regex/1.4.2/regex/#crate-features). Cutting out Unicode support can reduce the
  resulting file size as it can remove some large tables.
* [`winapi`](https://crates.io/crates/winapi) has [a large number](https://github.com/retep998/winapi-rs/blob/0.3.9/Cargo.toml#L25-L431) of features that
  limit which Windows API bindings it supports.
* [`web-sys`](https://crates.io/crates/web-sys) is another example similar to `winapi` that provides a [huge
  surface area](https://github.com/rustwasm/wasm-bindgen/blob/0.2.69/crates/web-sys/Cargo.toml#L32-L1395) of API bindings that are limited by using
  features.

## Extending behavior

The [`serde_json`](https://crates.io/crates/serde_json) package has a [`preserve_order` feature](https://github.com/serde-rs/json/blob/v1.0.60/Cargo.toml#L53-L56)
which [changes the behavior](https://github.com/serde-rs/json/blob/v1.0.60/src/map.rs#L23-L26) of JSON maps to preserve the
order that keys are inserted. Notice that it enables an optional dependency
[`indexmap`](https://crates.io/crates/indexmap) to implement the new behavior.

When changing behavior like this, be careful to make sure the changes are
[SemVer compatible](../semver-compatibility.md). That is, enabling the feature should not break code that
usually builds with the feature off.

Source: [`features-examples`](https://doc.rust-lang.org/1.100.1/cargo/reference/features-examples.html).
