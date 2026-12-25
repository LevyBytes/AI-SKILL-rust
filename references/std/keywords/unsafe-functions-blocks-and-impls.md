# Keyword `unsafe`: marking items and using blocks and `impl`s

## Marking elements as `unsafe`

`unsafe` can be used on functions. Note that functions and statics declared
in [`extern`](extern-keyword.md) blocks are implicitly marked as `unsafe` (but not functions
declared as `extern "something" fn ...`). Mutable statics are always unsafe,
wherever they are declared. Methods can also be declared as `unsafe`:

```rust
# #![allow(dead_code)]
static mut FOO: &str = "hello";

unsafe fn unsafe_fn() {}

unsafe extern "C" {
    fn unsafe_extern_fn();
    static BAR: *mut u32;
}

trait SafeTraitWithUnsafeMethod {
    unsafe fn unsafe_method(&self);
}

struct S;

impl S {
    unsafe fn unsafe_method_on_struct() {}
}
```

Traits can also be declared as `unsafe`:

```rust
unsafe trait UnsafeTrait {}
```

Since `unsafe fn` and `unsafe trait` indicate that there is a safety
contract that the compiler cannot enforce, documenting it is important. The
standard library has many examples of this, like the following which is an
extract from [`Vec::set_len`](../../alloc/vec/vec-struct/raw-parts/set-len.md). The `# Safety` section explains the contract
that must be fulfilled to safely call the function.

```rust,ignore
/// Forces the length of the vector to `new_len`.
///
/// This is a low-level operation that maintains none of the normal
/// invariants of the type. Normally changing the length of a vector
/// is done using one of the safe operations instead, such as
/// `truncate`, `resize`, `extend`, or `clear`.
///
/// # Safety
///
/// - `new_len` must be less than or equal to `capacity()`.
/// - The elements at `old_len..new_len` must be initialized.
pub unsafe fn set_len(&mut self, new_len: usize)
```

## Using `unsafe {}` blocks and `impl`s

Performing `unsafe` operations requires an `unsafe {}` block:

```rust
# #![allow(dead_code)]
#![deny(unsafe_op_in_unsafe_fn)]

/// Dereference the given pointer.
///
/// # Safety
///
/// `ptr` must be aligned and must not be dangling.
unsafe fn deref_unchecked(ptr: *const i32) -> i32 {
    // SAFETY: the caller is required to ensure that `ptr` is aligned and dereferenceable.
    unsafe { *ptr }
}

let a = 3;
let b = &a as *const _;
// SAFETY: `a` has not been dropped and references are always aligned,
// so `b` is a valid address.
unsafe { assert_eq!(*b, deref_unchecked(b)); };
```

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L2029).
