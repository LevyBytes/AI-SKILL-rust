# `hir::Ty` and `ty::Ty`: the written type and the compiler's type

We've been talking about [`ty::Ty`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.Ty.html) this whole time without addressing [`hir::Ty`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/hir/struct.Ty.html), but the latter
is also important to understand.

`hir::Ty` would represent *what* the user wrote, while `ty::Ty` is how the compiler sees the type and has more
information. Example:

```rust
fn foo(x: u32) -> u32 { x }
```

Here the HIR sees the types without "thinking" about them, it knows that the function takes an `u32` and returns
an `u32`. As far as `hir::Ty` is concerned those might be different types. But at the `ty::Ty` level the compiler
understands that they're the same type, in-depth lifetimes, etc...

To get from a `hir::Ty` to a `ty::Ty`, you can use the [`lower_ty`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_analysis/fn.lower_ty.html) function outside of bodies or
the [`TypeckResults::node_type()`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TypeckResults.html#method.node_type) method inside of bodies.

> **Warning**: Don't use `lower_ty` inside of bodies, because this can cause ICEs.

Source: [`type_checking`](https://doc.rust-lang.org/1.100.1/clippy/development/type_checking.html#hirty-and-tyty).
