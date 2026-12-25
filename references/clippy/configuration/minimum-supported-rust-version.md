# Specifying the minimum supported Rust version for Clippy

Projects that intend to support old versions of Rust can disable lints pertaining to newer features by specifying the
minimum supported Rust version (MSRV) in the Clippy configuration file.

```toml
msrv = "1.30.0"
```

The MSRV can also be specified as an attribute, like below.

```rust,ignore
#![feature(custom_inner_attributes)]
#![clippy::msrv = "1.30.0"]

fn main() {
    ...
}
```

You can also omit the patch version when specifying the MSRV, so `msrv = 1.30`
is equivalent to `msrv = 1.30.0`.

> **Note:** Some lints change their behavior depending on the configured MSRV.
> In some cases, Clippy may suppress a lint entirely to avoid suggesting APIs or
> syntax unavailable for the configured MSRV.
> In other cases, Clippy may emit the lint but choose an older compatible suggestion.

> **Note:** `custom_inner_attributes` is an unstable feature, so it has to be
> enabled explicitly.

Lints that recognize this configuration option can be
found [here](https://rust-lang.github.io/rust-clippy/master/index.html#msrv)

Source: [`configuration`](https://doc.rust-lang.org/1.100.1/clippy/configuration.html#specifying-the-minimum-supported-rust-version).
