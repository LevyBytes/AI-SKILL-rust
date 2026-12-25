# Capturing and slice patterns

r[type.closure.capture.precision.slice-patterns]

r[type.closure.capture.precision.slice-patterns.slices]
Matching a slice against a [slice pattern](../../../patterns/slice-patterns.md) other than one with only a single [rest pattern](../../../patterns/rest-pattern.md) (i.e. `[..]`) is treated as a read of the length from the slice and captures the slice by `ImmBorrow`.

```rust,compile_fail,E0502
let x: &mut [u8] = &mut [];
let c = || match x { // Captures `*x` by `ImmBorrow`.
    &mut [] => (),
//       ^^
// This matches a slice of exactly zero elements. To know whether the
// scrutinee matches, the length must be read, causing the slice to
// be captured.
    _ => (),
};
let _ = &mut *x; // ERROR: Cannot borrow `*x` as mutable.
c();
```

```rust,no_run
let x: &mut [u8] = &mut [];
let c = || match x { // Does not capture `*x`.
    [..] => (),
//   ^^ Rest pattern.
};
let _ = &mut *x; // OK
c();
```

> [!NOTE]
> Perhaps surprisingly, even though the length is contained in the (wide) *pointer* to the slice, it is the place of the *pointee* (the slice) that is treated as read and is captured.
>
> ```rust,no_run
> fn f<'l: 's, 's>(x: &'s mut &'l [u8]) -> impl Fn() + 'l {
>     // The closure outlives `'l` because it captures `**x`. If
>     // instead it captured `*x`, it would not live long enough
>     // to satisfy the `impl Fn() + 'l` bound.
>     || match *x { // Captures `**x` by `ImmBorrow`.
>         &[] => (),
>         _ => (),
>     }
> }
> ```
>
> In this way, the behavior is consistent with dereferencing to the slice in the scrutinee.
>
> ```rust,no_run
> fn f<'l: 's, 's>(x: &'s mut &'l [u8]) -> impl Fn() + 'l {
>     || match **x { // Captures `**x` by `ImmBorrow`.
>         [] => (),
>         _ => (),
>     }
> }
> ```
>
> For details, see [Rust PR #138961](https://github.com/rust-lang/rust/pull/138961).

r[type.closure.capture.precision.slice-patterns.arrays]
As the length of an array is fixed by its type, matching an array against a slice pattern does not by itself capture the place.

```rust,no_run
let x: [u8; 1] = [0];
let c = || match x { // Does not capture `x`.
    [_] => (), // Length is fixed.
};
x; // OK: `x` can be moved here.
c();
```

Source: [`closure`](https://doc.rust-lang.org/1.100.1/reference/types/closure.html#capturing-and-slice-patterns).
