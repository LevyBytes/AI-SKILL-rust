# `Iterator`: `copied` and `cloned`

## `copied`

```rust
fn copied<'a, T>(self) -> Copied<Self>
where
    T: Copy + 'a,
    Self: Sized + Iterator<Item = &'a T>,
```

Provided. Stable since 1.36.0; const is nightly-only: `const_iter`.

Creates an iterator which copies all of its elements.

This is useful when you have an iterator over `&T`, but you need an
iterator over `T`.

### Examples

```rust
let a = [1, 2, 3];

let v_copied: Vec<_> = a.iter().copied().collect();

// copied is the same as .map(|&x| x)
let v_map: Vec<_> = a.iter().map(|&x| x).collect();

assert_eq!(v_copied, [1, 2, 3]);
assert_eq!(v_map, [1, 2, 3]);
```

## `cloned`

```rust
fn cloned<'a, T>(self) -> Cloned<Self>
where
    T: Clone + 'a,
    Self: Sized + Iterator<Item = &'a T>,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Creates an iterator which [`clone`](../../../clone/clone-trait/clone-and-clone-from.md#clone)s all of its elements.

This is useful when you have an iterator over `&T`, but you need an
iterator over `T`.

There is no guarantee whatsoever about the `clone` method actually
being called *or* optimized away. So code should not depend on
either.

### Examples

Basic usage:

```rust
let a = [1, 2, 3];

let v_cloned: Vec<_> = a.iter().cloned().collect();

// cloned is the same as .map(|&x| x), for integers
let v_map: Vec<_> = a.iter().map(|&x| x).collect();

assert_eq!(v_cloned, [1, 2, 3]);
assert_eq!(v_map, [1, 2, 3]);
```

To get the best performance, try to clone late:

```rust
let a = [vec![0_u8, 1, 2], vec![3, 4], vec![23]];
// don't do this:
let slower: Vec<_> = a.iter().cloned().filter(|s| s.len() == 1).collect();
assert_eq!(&[vec![23]], &slower[..]);
// instead call `cloned` late
let faster: Vec<_> = a.iter().filter(|s| s.len() == 1).cloned().collect();
assert_eq!(&[vec![23]], &faster[..]);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3517).
