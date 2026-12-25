# Integer types: `unchecked_sub`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `unchecked_sub`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_sub(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.79.0; const since 1.79.0.

Unchecked integer subtraction. Computes `self - rhs`, assuming overflow
cannot occur.

Calling `x.unchecked_sub(y)` is semantically equivalent to calling
`x.`[`checked_sub`](checked-sub-and-overflowing-sub.md#checked_sub)`(y).`[`unwrap_unchecked`](../../../option/option-enum/unwrap-unchecked.md)`()`.

If you're just trying to avoid the panic in debug mode, then **do not**
use this.  Instead, you're looking for [`wrapping_sub`](saturating-sub-and-wrapping-sub.md#wrapping_sub).

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_sub(self, rhs: Self) -> Self
```

`impl u64`. Stable since 1.79.0; const since 1.79.0.

Unchecked integer subtraction. Computes `self - rhs`, assuming overflow
cannot occur.

Calling `x.unchecked_sub(y)` is semantically equivalent to calling
`x.`[`checked_sub`](checked-sub-and-overflowing-sub.md#checked_sub)`(y).`[`unwrap_unchecked`](../../../option/option-enum/unwrap-unchecked.md)`()`.

If you're just trying to avoid the panic in debug mode, then **do not**
use this.  Instead, you're looking for [`wrapping_sub`](saturating-sub-and-wrapping-sub.md#wrapping_sub).

If you find yourself writing code like this:

```rust
# let foo = 30_u32;
# let bar = 20;
if foo >= bar {
    // SAFETY: just checked it will not overflow
    let diff = unsafe { foo.unchecked_sub(bar) };
    // ... use diff ...
}
```

Consider changing it to

```rust
# let foo = 30_u32;
# let bar = 20;
if let Some(diff) = foo.checked_sub(bar) {
    // ... use diff ...
}
```

As that does exactly the same thing -- including telling the optimizer
that the subtraction cannot overflow -- but avoids needing `unsafe`.

### Safety

For the signed types:

This results in undefined behavior when
`self - rhs > i64::MAX` or `self - rhs < i64::MIN`,
i.e. when [`checked_sub`](checked-sub-and-overflowing-sub.md#checked_sub) would return `None`.

For the unsigned types:

This results in undefined behavior when
`self - rhs < u64::MIN`,
i.e. when [`checked_sub`](checked-sub-and-overflowing-sub.md#checked_sub) would return `None`.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
