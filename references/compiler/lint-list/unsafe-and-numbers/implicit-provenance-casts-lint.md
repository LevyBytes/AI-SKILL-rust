# `implicit_provenance_casts` lint (allowed by default)

The `implicit_provenance_casts` lint detects integer-to-pointer and pointer-to-integer
casts.

## Example

```rust
#![feature(strict_provenance_lints)]
#![warn(implicit_provenance_casts)]

fn main() {
    let x: u8 = 37;
    let addr: usize = &x as *const u8 as usize;
    let _ptr = addr as *const u8;
}
```

This will produce:

```text
warning: cast from `*const u8` to `usize` implicitly exposes pointer provenance
 --> lint_example.rs:6:23
  |
6 |     let addr: usize = &x as *const u8 as usize;
  |                       ^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = help: if conforming to strict provenance is not possible, use `.expose_provenance()`
  = note: for more information, visit <https://doc.rust-lang.org/std/ptr/index.html#provenance>
note: the lint level is defined here
 --> lint_example.rs:2:9
  |
2 | #![warn(implicit_provenance_casts)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^
help: use `.addr()` to obtain the address of a pointer
  |
6 -     let addr: usize = &x as *const u8 as usize;
6 +     let addr: usize = (&x as *const u8).addr();
  |


warning: cast from `usize` to `*const u8` implicitly relies on exposed provenance
 --> lint_example.rs:7:16
  |
7 |     let _ptr = addr as *const u8;
  |                ^^^^^^^^^^^^^^^^^
  |
  = help: if conforming to strict provenance is not possible, use `std::ptr::with_exposed_provenance()`
  = note: for more information, visit <https://doc.rust-lang.org/std/ptr/index.html#provenance>
help: use `.with_addr()` to adjust the address of a valid pointer in the same allocation
  |
7 -     let _ptr = addr as *const u8;
7 +     let _ptr = (...).with_addr(addr);
  |
```

## Explanation

This lint exists to help migrate code to [*Strict Provenance* APIs](../../../core/ptr/strict-provenance.md#strict-provenance) where
possible, and make remaining uses of [*Exposed Provenance*](../../../core/ptr/exposed-provenance.md#exposed-provenance) explicit.
For more information on pointer provenance, see the [`std::ptr` documentation](../../../core/ptr/provenance.md#provenance).

Earlier versions of Rust did not have a clear answer how integer-to-pointer and
pointer-to-integer casts interact with provenance. Such casts are now defined to use the
exposed provenance model, but in many cases the code can be updated to strict provenance
APIs, which is preferable as it enables more precise reasoning about unsafe code, both by
humans and by tools like [Miri](https://github.com/rust-lang/miri).

However, there are situations where exposed provenance is required or following the strict
provenance model requires major refactorings. In those cases, it's still useful to replace
the `as` casts with equivalent explicit use of exposed provenance APIs and a comment
explaining why they are needed.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#implicit-provenance-casts).
