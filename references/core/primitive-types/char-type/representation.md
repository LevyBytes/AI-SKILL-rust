# Primitive type `char`: representation in memory

## Representation

`char` is always four bytes in size. This is a different representation than
a given character would have as part of a [`String`](../../../alloc/string/string-struct/string-struct.md). For example:

```rust
let v = vec!['h', 'e', 'l', 'l', 'o'];

// five elements times four bytes for each element
assert_eq!(20, v.len() * size_of::<char>());

let s = String::from("hello");

// five elements times one byte per element
assert_eq!(5, s.len() * size_of::<u8>());
```

As always, remember that a human intuition for 'character' might not map to
Unicode's definitions. For example, despite looking similar, the 'é'
character is one Unicode code point while 'é' is two Unicode code points:

```rust
let mut chars = "é".chars();
// U+00e9: 'latin small letter e with acute'
assert_eq!(Some('\u{00e9}'), chars.next());
assert_eq!(None, chars.next());

let mut chars = "é".chars();
// U+0065: 'latin small letter e'
assert_eq!(Some('\u{0065}'), chars.next());
// U+0301: 'combining acute accent'
assert_eq!(Some('\u{0301}'), chars.next());
assert_eq!(None, chars.next());
```

This means that the contents of the first string above _will_ fit into a
`char` while the contents of the second string _will not_. Trying to create
a `char` literal with the contents of the second string gives an error:

```text
error: character literal may only contain one codepoint: 'é'
let c = 'é';
        ^^^
```

Another implication of the 4-byte fixed size of a `char` is that
per-`char` processing can end up using a lot more memory:

```rust
let s = String::from("love: ❤️");
let v: Vec<char> = s.chars().collect();

assert_eq!(12, size_of_val(&s[..]));
assert_eq!(32, size_of_val(&v[..]));
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L422).
