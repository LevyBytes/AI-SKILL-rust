# `dangling_pointers_from_locals` lint (warn by default)

The `dangling_pointers_from_locals` lint detects getting a pointer to data
of a local that will be dropped at the end of the function.

## Example

```rust
fn f() -> *const u8 {
    let x = 0;
    &x // returns a dangling ptr to `x`
}
```

This will produce:

```text
warning: function returns a dangling pointer to dropped local variable `x`
 --> lint_example.rs:4:5
  |
2 | fn f() -> *const u8 {
  |           --------- return type is `*const u8`
3 |     let x = 0;
  |         - local variable `x` is dropped at the end of the function
4 |     &x // returns a dangling ptr to `x`
  |     ^^
  |
  = note: a dangling pointer is safe, but dereferencing one is undefined behavior
  = note: for more information, see <https://doc.rust-lang.org/reference/destructors.html>
  = note: `#[warn(dangling_pointers_from_locals)]` on by default
```

## Explanation

Returning a pointer from a local value will not prolong its lifetime,
which means that the value can be dropped and the allocation freed
while the pointer still exists, making the pointer dangling.
This is not an error (as far as the type system is concerned)
but probably is not what the user intended either.

If you need stronger guarantees, consider using references instead,
as they are statically verified by the borrow-checker to never dangle.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#dangling-pointers-from-locals).
