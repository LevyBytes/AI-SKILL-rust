# Rust 1.44.0 (2020-06-04): Language, Compiler and Internal Only

## Language

- [You can now use `async/.await` with `#[no_std]` enabled.](https://github.com/rust-lang/rust/pull/69033/)
- [Added the `unused_braces` lint.](https://github.com/rust-lang/rust/pull/70081/)

**Syntax-only changes**

- [Expansion-driven outline module parsing](https://github.com/rust-lang/rust/pull/69838/)

```rust
#[cfg(FALSE)]
mod foo {
    mod bar {
        mod baz; // `foo/bar/baz.rs` doesn't exist, but no error!
    }
}
```

These are still rejected semantically, so you will likely receive an error but
these changes can be seen and parsed by macros and conditional compilation.

## Compiler

- [Rustc now respects the `-C codegen-units` flag in incremental mode.](https://github.com/rust-lang/rust/pull/70156/)
  Additionally when in incremental mode rustc defaults to 256 codegen units.
- [Refactored `catch_unwind` to have zero-cost, unless unwinding is enabled and
  a panic is thrown.](https://github.com/rust-lang/rust/pull/67502/)
- [Added tier 3\* support for the `aarch64-unknown-none` and
  `aarch64-unknown-none-softfloat` targets.](https://github.com/rust-lang/rust/pull/68334/)
- [Added tier 3 support for `arm64-apple-tvos` and
  `x86_64-apple-tvos` targets.](https://github.com/rust-lang/rust/pull/68191/)

## Internal Only

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc and
related tools.

- [dep_graph Avoid allocating a set on when the number reads are small.](https://github.com/rust-lang/rust/pull/69778/)
- [Replace big JS dict with JSON parsing.](https://github.com/rust-lang/rust/pull/71250/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
