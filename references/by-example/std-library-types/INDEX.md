# Std library types

- Open when listing the growable and heap types that `std` adds to the primitives. [Std library types: overview](std-library-types.md).
- Open when comparing the stack size of a `Point` with that of a boxed one. [Box, stack and heap](box-stack-and-heap.md).
- Open when trying `push`, `pop`, `len`, indexing and iteration on a `Vec<i32>`. [Vectors](vectors.md).
- Open when reversing words, trimming characters or replacing part of a text. [Strings: `String` and `&str`](strings.md).
- Open when writing `\x3F`, `\u{211D}` or `r#"..."#`. [Literals and escapes: raw strings and escapes in string literals](raw-strings-and-escapes-in-string-literals.md).
- Open when text is not UTF-8, or a `b"..."` literal is needed. [Byte strings and other encodings](byte-strings-and-other-encodings.md).
- Open when an integer division by zero should return `None`. [`Option`](option.md).
- Open when division, square root and logarithm should say why they failed. [`Result` with a math error enum](result.md).
- Open when a chain of fallible math calls should replace nested `match` expressions. [`?` on `Result`](the-question-mark-operator.md).
- Open when dividing by zero should stop the thread after its resources are freed. [`panic!` and unwinding](panic.md).
- Open when inserting, looking up, removing and listing entries by name. [`HashMap`: a phone book](hash-map.md).
- Open when a struct such as a login account should be a key through `Eq` and `Hash`. [Alternate/custom key types for `HashMap`](custom-hash-map-keys.md).
- Open when duplicates should be refused, or a union, difference or intersection is wanted. [`HashSet`: unique values and set operations](hash-set.md).
- Open when printing the count as clones are made and dropped. [`Rc`: counting owners](rc.md).
- Open when ten threads should read the same string. [Arc: sharing a value between threads](arc.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
