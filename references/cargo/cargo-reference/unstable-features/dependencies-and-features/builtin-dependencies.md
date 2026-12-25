# `builtin-dependencies`: declaring `std`, `core` or `alloc` in `[dependencies]`

* Tracking Issue: [rust-lang/cargo#16960](https://github.com/rust-lang/cargo/issues/16960)

- RFC: [rust-lang/rfcs#3875](https://rust-lang.github.io/rfcs/3875-build-std-explicit-dependencies.html)

Allows specifying dependencies on standard library crates, like so:

```toml
[dependencies]
std = { builtin = true, optional = true }
core = { builtin = true}
```

Specifying builtin dependencies explicitly pairs well with `-Zbuild-std` and is
also useful for `#[no_std]` crates. See the RFC for further details.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#builtin-dependencies).
