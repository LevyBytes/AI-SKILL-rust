# Upvar inference: `ExprUseVisitor`, `Delegate` callbacks and capture modes

1. `rust-lldb build/host/stage1/bin/rustc test.rs`
2. In lldb:
    1. `b upvar.rs:134`  // Setting the breakpoint on a certain line in the upvar.rs file
    2. `r`  // Run the program until it hits the breakpoint

Let's start with [`upvar.rs`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/upvar/index.html).
This file has something called the [`euv::ExprUseVisitor`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/expr_use_visitor/struct.ExprUseVisitor.html) which walks the source of the closure and
invokes a callback for each upvar that is borrowed, mutated, or moved.

```rust
fn main() {
    let mut x = vec![21];
    let _cl = || {
        let y = x[0];  // 1.
        x[0] += 1;  // 2.
    };
}
```

In the above example, our visitor will be called twice, for the lines marked 1 and 2,
once for a shared borrow and another one for a mutable borrow.
It will also tell us what was borrowed.

The callbacks are defined by implementing the [`Delegate`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/expr_use_visitor/trait.Delegate.html) trait.
The [`InferBorrowKind`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/upvar/struct.InferBorrowKind.html) type implements `Delegate` and keeps a map that
records for each upvar which mode of capture was required.
The modes of capture can be `ByValue` (moved) or `ByRef` (borrowed).
For `ByRef` borrows, the possible [`BorrowKind`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/enum.BorrowKind.html)s are `ImmBorrow`,
`UniqueImmBorrow`, `MutBorrow` as defined in the
[`compiler/rustc_middle/src/ty/mod.rs`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/index.html).

`Delegate` defines a few different methods (the different callbacks):
**consume** for *move* of a variable, **borrow** for a *borrow* of some kind (shared or mutable),
and **mutate** when we see an *assignment* of something.

All of these callbacks have a common argument *cmt* which stands for Category,
Mutability and Type and is defined in [`compiler/rustc_hir_typeck/src/expr_use_visitor.rs`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/expr_use_visitor/index.html).
Borrowing from the code comments, "`cmt` is a complete categorization of a value indicating where it
originated and how it is located, as well as the mutability of the memory in
which the value is stored". Based on the callback (consume, borrow etc.), we
will call the relevant `adjust_upvar_borrow_kind_for_<something>` and pass the `cmt` along.
Once the borrow type is adjusted, we store it in the table,
which basically says what borrows were made for each closure.

```rust,ignore
self.tables
    .borrow_mut()
    .upvar_capture_map
    .extend(delegate.adjust_upvar_captures);
```

Source: [`closure`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/closure.md#inferences-in-the-compiler).
