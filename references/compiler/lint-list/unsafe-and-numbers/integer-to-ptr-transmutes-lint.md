# `integer_to_ptr_transmutes` lint (warn by default)

The `integer_to_ptr_transmutes` lint detects integer to pointer
transmutes where the resulting pointers are undefined behavior to dereference.

## Example

```rust
fn foo(a: usize) -> *const u8 {
   unsafe {
       std::mem::transmute::<usize, *const u8>(a)
   }
}
```

This will produce:

```text
warning: transmuting an integer to a pointer creates a pointer without provenance
 --> lint_example.rs:4:8
  |
4 |        std::mem::transmute::<usize, *const u8>(a)
  |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: this is dangerous because dereferencing the resulting pointer is undefined behavior
  = note: exposed provenance semantics can be used to create a pointer based on some previously exposed provenance
  = help: for more information about transmute, see <https://doc.rust-lang.org/std/mem/fn.transmute.html#transmutation-between-pointers-and-integers>
  = help: for more information about exposed provenance, see <https://doc.rust-lang.org/std/ptr/index.html#exposed-provenance>
  = help: if you truly mean to create a pointer without provenance, use `std::ptr::without_provenance_mut`
  = note: `#[warn(integer_to_ptr_transmutes)]` on by default
help: use `std::ptr::with_exposed_provenance` instead to use a previously exposed provenance
  |
4 -        std::mem::transmute::<usize, *const u8>(a)
4 +        std::ptr::with_exposed_provenance::<u8>(a)
  |
```

## Explanation

Any attempt to use the resulting pointers are undefined behavior as the resulting
pointers won't have any provenance.

Alternatively, [`std::ptr::with_exposed_provenance`](../../../core/ptr/with-exposed-provenance.md) should be used, as they do not
carry the provenance requirement. If wanting to create pointers without provenance
[`std::ptr::without_provenance`](../../../core/ptr/without-provenance.md) should be used instead.

See [`std::mem::transmute`](../../../core/intrinsics/transmute/transmute-function.md) in the reference for more details.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#integer-to-ptr-transmutes).
