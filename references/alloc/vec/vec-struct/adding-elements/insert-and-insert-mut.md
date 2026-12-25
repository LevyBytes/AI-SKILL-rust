# `Vec`: inserting at an index with `insert` and `insert_mut`

## `insert`

```rust
pub fn insert(&mut self, index: usize, element: T)
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0.

Inserts an element at position `index` within the vector, shifting all
elements after it to the right.

### Panics

Panics if `index > len`.

### Examples

```rust
let mut vec = vec!['a', 'b', 'c'];
vec.insert(1, 'd');
assert_eq!(vec, ['a', 'd', 'b', 'c']);
vec.insert(4, 'e');
assert_eq!(vec, ['a', 'd', 'b', 'c', 'e']);
```

### Time complexity

Takes *O*([`Vec::len`](../len-and-is-empty.md#len)) time. All items after the insertion index must be
shifted to the right. In the worst case, all elements are shifted when
the insertion index is 0.

## `insert_mut`

```rust
#[must_use = "if you don't need a reference to the value, use `Vec::insert` instead"]
pub fn insert_mut(&mut self, index: usize, element: T) -> &mut T
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.95.0.

Inserts an element at position `index` within the vector, shifting all
elements after it to the right, and returning a reference to the new
element.

### Panics

Panics if `index > len`.

### Examples

```rust
let mut vec = vec![1, 3, 5, 9];
let x = vec.insert_mut(3, 6);
*x += 1;
assert_eq!(vec, [1, 3, 5, 7, 9]);
```

### Time complexity

Takes *O*([`Vec::len`](../len-and-is-empty.md#len)) time. All items after the insertion index must be
shifted to the right. In the worst case, all elements are shifted when
the insertion index is 0.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L2226).
