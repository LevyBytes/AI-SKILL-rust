# `const_evaluatable_unchecked` lint (warn by default)

The `const_evaluatable_unchecked` lint detects a generic constant used
in a type.

## Example

```rust
const fn foo<T>() -> usize {
    if size_of::<*mut T>() < 8 { // size of *mut T does not depend on T
        4
    } else {
        8
    }
}

fn test<T>() {
    let _ = [0; foo::<T>()];
}
```

This will produce:

```text
warning: cannot use constants which depend on generic parameters in types
  --> lint_example.rs:11:17
   |
11 |     let _ = [0; foo::<T>()];
   |                 ^^^^^^^^^^
   |
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #76200 <https://github.com/rust-lang/rust/issues/76200>
   = note: `#[warn(const_evaluatable_unchecked)]` (part of `#[warn(future_incompatible)]`) on by default
```

## Explanation

In the 1.43 release, some uses of generic parameters in array repeat
expressions were accidentally allowed. This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints)
lint to transition this to a hard error in the future. See [issue
#76200](https://github.com/rust-lang/rust/issues/76200) for a more detailed description and possible fixes.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#const-evaluatable-unchecked).
