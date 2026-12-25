# `Rc`: `get_mut_unchecked`

```rust
pub unsafe fn get_mut_unchecked(this: &mut Self) -> &mut T
```

`impl<T: ?Sized, A: Allocator> Rc<T, A>`. Nightly-only: `get_mut_unchecked`.

Returns a mutable reference into the given `Rc`,
without any check.

See also [`get_mut`](get-mut.md), which is safe and does appropriate checks.

## Safety

If any other `Rc` or [`Weak`](../../weak-struct/weak-struct.md) pointers to the same allocation exist, then
they must not be dereferenced or have active borrows for the duration
of the returned borrow, and their inner type must be exactly the same as the
inner type of this Rc (including lifetimes). This is trivially the case if no
such pointers exist, for example immediately after `Rc::new`.

## Examples

```rust
#![feature(get_mut_unchecked)]

use std::rc::Rc;

let mut x = Rc::new(String::new());
unsafe {
    Rc::get_mut_unchecked(&mut x).push_str("foo")
}
assert_eq!(*x, "foo");
```

Other `Rc` pointers to the same allocation must be to the same type.

```rust,no_run
#![feature(get_mut_unchecked)]

use std::rc::Rc;

let x: Rc<str> = Rc::from("Hello, world!");
let mut y: Rc<[u8]> = x.clone().into();
unsafe {
    // this is Undefined Behavior, because x's inner type is str, not [u8]
    Rc::get_mut_unchecked(&mut y).fill(0xff); // 0xff is invalid in UTF-8
}
println!("{}", &*x); // Invalid UTF-8 in a str
```

Other `Rc` pointers to the same allocation must be to the exact same type, including lifetimes.

```rust,no_run
#![feature(get_mut_unchecked)]

use std::rc::Rc;

let x: Rc<&str> = Rc::new("Hello, world!");
{
    let s = String::from("Oh, no!");
    let mut y: Rc<&str> = x.clone();
    unsafe {
        // this is Undefined Behavior, because x's inner type
        // is &'long str, not &'short str
        *Rc::get_mut_unchecked(&mut y) = &s;
    }
}
println!("{}", &*x); // Use-after-free
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L2088).
