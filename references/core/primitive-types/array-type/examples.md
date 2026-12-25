# Primitive type `array`: examples of iteration, slicing, patterns and conversion

## Examples

```rust
let mut array: [i32; 3] = [0; 3];

array[1] = 1;
array[2] = 2;

assert_eq!([1, 2], &array[1..]);

// This loop prints: 0 1 2
for x in array {
    print!("{x} ");
}
```

You can also iterate over reference to the array's elements:

```rust
let array: [i32; 3] = [0; 3];

for x in &array { }
```

You can use `<ArrayType>::try_from(slice)` or `slice.try_into()` to get an array from
a slice:

```rust
let bytes: [u8; 3] = [1, 0, 2];
assert_eq!(1, u16::from_le_bytes(<[u8; 2]>::try_from(&bytes[0..2]).unwrap()));
assert_eq!(512, u16::from_le_bytes(bytes[1..3].try_into().unwrap()));
```

You can use a [slice pattern](../../../language/patterns/slice-patterns.md#slice-patterns) to move elements out of an array:

```rust
fn move_away(_: String) { /* Do interesting things. */ }

let [john, roa] = ["John".to_string(), "Roa".to_string()];
move_away(john);
move_away(roa);
```

Arrays can be created from homogeneous tuples of appropriate length:

```rust
let tuple: (u32, u32, u32) = (1, 2, 3);
let array: [u32; 3] = tuple.into();
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L802).
