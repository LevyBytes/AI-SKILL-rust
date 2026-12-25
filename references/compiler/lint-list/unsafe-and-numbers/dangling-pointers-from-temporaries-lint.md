# `dangling_pointers_from_temporaries` lint (warn by default)

The `dangling_pointers_from_temporaries` lint detects getting a pointer to data
of a temporary that will immediately get dropped.

## Example

```rust
# #![allow(unused)]
# unsafe fn use_data(ptr: *const u8) { }
fn gather_and_use(bytes: impl Iterator<Item = u8>) {
    let x: *const u8 = bytes.collect::<Vec<u8>>().as_ptr();
    unsafe { use_data(x) }
}
```

This will produce:

```text
warning: this creates a dangling pointer because temporary `Vec<u8>` is dropped at end of statement
 --> lint_example.rs:5:51
  |
5 |     let x: *const u8 = bytes.collect::<Vec<u8>>().as_ptr();
  |                        -------------------------- ^^^^^^ pointer created here
  |                        |
  |                        this `Vec<u8>` is dropped at end of statement
  |
  = help: bind the `Vec<u8>` to a variable such that it outlives the pointer returned by `as_ptr`
  = note: a dangling pointer is safe, but dereferencing one is undefined behavior
  = note: returning a pointer to a local variable will always result in a dangling pointer
  = note: for more information, see <https://doc.rust-lang.org/reference/destructors.html>
  = note: `#[warn(dangling_pointers_from_temporaries)]` on by default
```

## Explanation

Getting a pointer from a temporary value will not prolong its lifetime,
which means that the value can be dropped and the allocation freed
while the pointer still exists, making the pointer dangling.
This is not an error (as far as the type system is concerned)
but probably is not what the user intended either.

If you need stronger guarantees, consider using references instead,
as they are statically verified by the borrow-checker to never dangle.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#dangling-pointers-from-temporaries).
