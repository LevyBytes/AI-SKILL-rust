# `Arc`: `get_mut_unchecked`

```rust
pub unsafe fn get_mut_unchecked(this: &mut Self) -> &mut T
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Nightly-only: `get_mut_unchecked`.

Returns a mutable reference into the given `Arc`,
without any check.

See also [`get_mut`](get-mut.md), which is safe and does appropriate checks.

## Safety

If any other `Arc` or [`Weak`](../../weak-struct/weak-struct.md) pointers to the same allocation exist, then
they must not be dereferenced or have active borrows for the duration
of the returned borrow, and their inner type must be exactly the same as the
inner type of this Arc (including lifetimes). This is trivially the case if no
such pointers exist, for example immediately after `Arc::new`.

## Examples

```rust
#![feature(get_mut_unchecked)]

use std::sync::Arc;

let mut x = Arc::new(String::new());
unsafe {
    Arc::get_mut_unchecked(&mut x).push_str("foo")
}
assert_eq!(*x, "foo");
```

Other `Arc` pointers to the same allocation must be to the same type.

```rust,no_run
#![feature(get_mut_unchecked)]

use std::sync::Arc;

let x: Arc<str> = Arc::from("Hello, world!");
let mut y: Arc<[u8]> = x.clone().into();
unsafe {
    // this is Undefined Behavior, because x's inner type is str, not [u8]
    Arc::get_mut_unchecked(&mut y).fill(0xff); // 0xff is invalid in UTF-8
}
println!("{}", &*x); // Invalid UTF-8 in a str
```

Other `Arc` pointers to the same allocation must be to the exact same type, including lifetimes.

```rust,no_run
#![feature(get_mut_unchecked)]

use std::sync::Arc;

let x: Arc<&str> = Arc::new("Hello, world!");
{
    let s = String::from("Oh, no!");
    let mut y: Arc<&str> = x.clone();
    unsafe {
        // this is Undefined Behavior, because x's inner type
        // is &'long str, not &'short str
        *Arc::get_mut_unchecked(&mut y) = &s;
    }
}
println!("{}", &*x); // Use-after-free
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2865).
