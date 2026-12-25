# `Vec`: `dedup_by`

```rust
pub fn dedup_by<F>(&mut self, same_bucket: F)
where
    F: FnMut(&mut T, &mut T) -> bool,
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.16.0.

Removes all but the first of consecutive elements in the vector that are
"equal" according to the given predicate function.

The predicate `same_bucket(x, p)` is passed references to two elements.
If it returns `true`, the element `x` is removed from the vector.

The element `p` occurs *before* `x` in the vector (`[.., p, .., x, ..]`),
so `same_bucket(x, p)` is receiving them in reversed order (unlike [`windows`](../../../../core/primitive-types/slice-type/chunks-and-windows/windows-and-array-windows.md)).

If the vector is sorted, this removes all duplicates. For more complicated predicates
however, the order (ascending vs. descending) can matter.

## Examples

```rust
let mut vec = vec!["foo", "bar", "Bar", "baz", "bar"];
vec.dedup_by(|x, p| x.eq_ignore_ascii_case(p));
assert_eq!(vec, ["foo", "bar", "baz", "bar"]);
```

Both references passed to `same_bucket` are mutable.
This allows merging elements by mutating `p` and returning `true`:

```rust
let mut ranges = vec![1..2, 2..4, 2..5, 8..9];

// Sort ranges by start, and if equal, by end (lexicographically)
// Sorting in reverse instead (`x.start.cmp(&p.start)...`) would later fail
ranges.sort_unstable_by(|p, x| p.start.cmp(&x.start).then(p.end.cmp(&x.end)));

// Merge touching (`1..2` and `2..4`) and then overlapping (`1..4` and `2..5`) ranges
ranges.dedup_by(|x, p| {
    if p.end >= x.start {
        p.end = p.end.max(x.end);
        true
    } else {
        false
    }
});

assert_eq!(ranges, [1..5, 8..9]);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L2612).
