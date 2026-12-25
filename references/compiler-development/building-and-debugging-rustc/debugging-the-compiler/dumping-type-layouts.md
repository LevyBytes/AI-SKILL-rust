# Dumping type layouts with `#[rustc_dump_layout]`

The internal attribute `#[rustc_dump_layout(...)]` can be used to dump the
[`Layout`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_public/abi/struct.Layout.html) of the type it is attached to.
For example:

```rust
#![feature(rustc_attrs)]

#[rustc_dump_layout(debug)]
type T<'a> = &'a u32;
```

Will emit the following:

The full example is in [dumping-type-layouts-example.txt](../../../../assets/compiler-development/dumping-type-layouts-example.txt), 41 lines.

Source: [`compiler-debugging`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/compiler-debugging.md#narrowing-bisecting-regressions).
