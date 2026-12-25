# `open-namespaces`: several packages in one API namespace

* Tracking Issue: [#13576](https://github.com/rust-lang/cargo/issues/13576)

Allow multiple packages to participate in the same API namespace

This can be enabled like so:

```toml
cargo-features = ["open-namespaces"]

[package]
# ...
```

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#open-namespaces).
