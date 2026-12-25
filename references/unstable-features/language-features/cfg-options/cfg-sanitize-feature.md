# `cfg_sanitize` language feature

The tracking issue for this feature is: [#39699](https://github.com/rust-lang/rust/issues/39699)

------------------------

The `cfg_sanitize` feature makes it possible to execute different code
depending on whether a particular sanitizer is enabled or not.

## Examples

```rust
#![feature(cfg_sanitize)]

#[cfg(sanitize = "thread")]
fn a() {
    // ...
}

#[cfg(not(sanitize = "thread"))]
fn a() {
    // ...
}

fn b() {
    if cfg!(sanitize = "leak") {
        // ...
    } else {
        // ...
    }
}
```

Source: [`cfg-sanitize`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/cfg-sanitize.html).
