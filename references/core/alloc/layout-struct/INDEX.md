# `std::alloc::Layout` struct and its methods

- Open when code passes a size and alignment pair to an allocator and needs the rules both must follow. [`std::alloc::Layout` struct](layout-struct.md).
- Open when a memory layout comes from two numbers and the power-of-two and overflow rules must be checked or promised. [`Layout`: building from a size and alignment with `from_size_align`, `from_size_alignment` and their unchecked forms](from-size-align-and-from-size-alignment.md).
- Open when an allocator or unsafe code needs the byte count or minimum alignment out of a layout it was given. [`Layout`: reading `size`, `align` and `alignment`](size-and-align.md).
- Open when memory must be allocated for one `T`, or for an existing value whose type may be a slice or trait object. [`Layout`: the layout of a type or value with `new`, `for_value` and `for_value_raw`](new-for-value-and-for-value-raw.md).
- Open when a zero-sized allocation still needs a non-null pointer with the right alignment. [`Layout`: `dangling_ptr`](dangling-ptr.md).
- Open when a block must meet a stricter alignment than its type requires. [`Layout`: raising the alignment with `align_to` and `adjust_alignment_to`](align-to-and-adjust-alignment-to.md).
- Open when a hand-built record needs filler bytes before its next field or at its end. [`Layout`: padding with `padding_needed_for` and `pad_to_align`](padding-needed-for-and-pad-to-align.md).
- Open when allocating room for `n` elements in a row, with or without padding between them. [`Layout`: repeated elements with `array`, `repeat` and `repeat_packed`](array-repeat-and-repeat-packed.md).
- Open when computing the layout and field offsets of a `#[repr(C)]` struct one field after another. [`Layout`: appending a field with `extend` and `extend_packed`](extend-and-extend-packed.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
