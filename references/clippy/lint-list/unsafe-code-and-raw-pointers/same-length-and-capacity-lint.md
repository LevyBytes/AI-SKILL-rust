# `clippy::same_length_and_capacity` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.94.0.

Message: `from_raw_parts` with same length and capacity

## What it does

Checks for usages of `Vec::from_raw_parts` and `String::from_raw_parts`
where the same expression is used for the length and the capacity.

## Why is this bad?

If the same expression is being passed for the length and
capacity, it is most likely a semantic error. In the case of a
Vec, for example, the only way to end up with one that has
the same length and capacity is by going through a boxed slice,
e.g. `Box::from(some_vec)`, which shrinks the capacity to match
the length.

## Example

```rust,no_run
#![feature(vec_into_raw_parts)]
let mut original: Vec::<i32> = Vec::with_capacity(20);
original.extend([1, 2, 3, 4, 5]);

let (ptr, mut len, cap) = original.into_raw_parts();

// I will add three more integers:
unsafe {
   let ptr = ptr as *mut i32;

   for i in 6..9 {
       *ptr.add(i - 1) = i as i32;
       len += 1;
   }
}

// But I forgot the capacity was separate from the length:
let reconstructed = unsafe { Vec::from_raw_parts(ptr, len, len) };
```

Use instead:

```rust,no_run
#![feature(vec_into_raw_parts)]
let mut original: Vec::<i32> = Vec::with_capacity(20);
original.extend([1, 2, 3, 4, 5]);

let (ptr, mut len, cap) = original.into_raw_parts();

// I will add three more integers:
unsafe {
   let ptr = ptr as *mut i32;

   for i in 6..9 {
       *ptr.add(i - 1) = i as i32;
       len += 1;
   }
}

// This time, leverage the previously saved capacity:
let reconstructed = unsafe { Vec::from_raw_parts(ptr, len, cap) };
```

Source: [`same_length_and_capacity.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/same_length_and_capacity.rs#L9).
