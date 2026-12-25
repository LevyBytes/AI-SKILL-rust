# `raw_borrows_via_references` lint (allowed by default)

The `raw_borrows_via_references` lint checks for references that decay immediately into raw borrows.

## Example

```rust
#![warn(raw_borrows_via_references)]

fn via_ref(x: *const (i32, i32)) -> *const i32 {
    unsafe { &(*x).0 as *const i32 }
}

fn main() {
    let x = (0, 1);
    let _r = via_ref(&x);
}
```

This will produce:

```text
warning: creating an intermediate reference implies aliasing requirements even when immediately cast to a raw pointers
 --> lint_example.rs:4:14
  |
4 |     unsafe { &(*x).0 as *const i32 }
  |              ^^^^^^^^^^^^^^^^^^^^^
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![warn(raw_borrows_via_references)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: consider using `&raw const` for a safer and more explicit raw pointer
  |
4 -     unsafe { &(*x).0 as *const i32 }
4 +     unsafe { &raw const (*x).0 }
  |
```

## Explanation

Creating unnecessary references is discouraged because it makes code
less explicit and can lead to undefined behavior. Creating a reference
induces aliasing assumptions that the compiler relies on, so an
otherwise-pointless reference can cause undefined behavior even when the
reference is never read through. Avoiding them keeps the code more
explicit and easier to reason about.

See the [Reference](../../../language/unsafety/behavior-considered-undefined.md) for the full set of validity requirements that
references must uphold.

This lint is "allow" by default because it will trigger for a large
amount of existing Rust code.
Eventually it is desired for this to become warn-by-default.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#raw-borrows-via-references).
