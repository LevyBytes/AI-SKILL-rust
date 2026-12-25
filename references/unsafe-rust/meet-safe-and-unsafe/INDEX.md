# Meet Safe and Unsafe

- Open when explaining why Rust has two languages in one, safe and unsafe. [Meet Safe and Unsafe](meet-safe-and-unsafe.md).
- Open when deciding whether a function, trait or block should be marked `unsafe`, and which contract that states. [How Safe and Unsafe Interact: What the `unsafe` keyword declares](what-the-unsafe-keyword-declares.md).
- Open when a wrong `Ord` or other user implementation must not cause memory errors. [Why unsafe code cannot trust safe traits](why-unsafe-code-cannot-trust-safe-traits.md).
- Open when listing the behaviors that are never allowed, such as dangling pointers, data races and invalid values. [What Unsafe Rust Can Do: undefined behavior](what-unsafe-rust-can-do.md).
- Open when changing `<` to `<=` in safe code breaks an unsafe block nearby. [Working with Unsafe: Soundness of a function that indexes unchecked](soundness-of-a-function-that-indexes-unchecked.md).
- Open when a private field protects an invariant, such as the capacity of a vector, from safe callers. [Privacy as the boundary of unsafe code](privacy-as-the-boundary-of-unsafe-code.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
