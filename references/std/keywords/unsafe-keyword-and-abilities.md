# Keyword `unsafe`: its two meanings and the abilities it adds

Code or interfaces whose [memory safety](../../book/advanced-features/unsafe-rust/unsafe-superpowers.md) cannot be verified by the type
system.

The `unsafe` keyword has two uses:

- to declare the existence of contracts the compiler can't check,
- and to declare that a programmer has checked that these contracts have been upheld.

Typically, each `unsafe` is either of the first or second kind: `unsafe fn` and `unsafe trait`
declare the existence of an unsafe contract; `unsafe {}` and `unsafe impl` declare that an
unsafe contract (which must have been declared elsewhere) is being upheld.

However, historically, these two are not mutually exclusive: the body of an `unsafe fn` is, on
old editions, treated like an unsafe block, which means that this use of `unsafe` both declares
the existence of a contract to call the current function, and declares that the contracts of the
unsafe operations inside this function are being upheld. The `unsafe_op_in_unsafe_fn` lint can
be enabled to change that and make `unsafe fn` only play the former role. That lint is enabled
by default since edition 2024.

## Unsafe abilities

**No matter what, Safe Rust can't cause Undefined Behavior**. This is
referred to as [soundness](https://rust-lang.github.io/unsafe-code-guidelines/glossary.html#soundness-of-code--of-a-library): a well-typed program actually has the desired
properties. The [Nomicon](../../unsafe-rust/meet-safe-and-unsafe/what-the-unsafe-keyword-declares.md) has a more detailed explanation
on the subject.

To ensure soundness, Safe Rust is restricted enough that it can be
automatically checked. Sometimes, however, it is necessary to write code
that is correct for reasons which are too clever for the compiler to
understand. In those cases, you need to use Unsafe Rust.

Here are the abilities Unsafe Rust has in addition to Safe Rust:

- Dereference [raw pointers](../../language/type-system/types/pointer-types.md)
- Implement `unsafe` [`trait`](trait-keyword.md)s
- Call `unsafe` functions
- Mutate [`static`](static-keyword.md)s (including [`extern`](extern-keyword.md)al ones)
- Access fields of [`union`](union-keyword.md)s

However, this extra power comes with extra responsibilities: it is now up to
you to ensure soundness. The `unsafe` keyword helps by clearly marking the
pieces of code that need to worry about this.

### The different meanings of `unsafe`

Not all uses of `unsafe` are equivalent: some are here to mark the existence
of a contract the programmer must check, others are to say "I have checked
the contract, go ahead and do this". The following
[discussion on Rust Internals](https://internals.rust-lang.org/t/what-does-unsafe-mean/6696) has more in-depth explanations about this but
here is a summary of the main points:

- `unsafe fn`: calling this function means abiding by a contract the
compiler cannot enforce.
- `unsafe trait`: implementing the [`trait`](trait-keyword.md) means abiding by a
contract the compiler cannot enforce.
- `unsafe {}`: the contract necessary to call the operations inside the
block has been checked by the programmer and is guaranteed to be respected.
- `unsafe impl`: the contract necessary to implement the trait has been
checked by the programmer and is guaranteed to be respected.

On old editions, `unsafe fn` also acts like an `unsafe {}` block around the code inside the
function. This means it is not just a signal to the caller, but also promises that the
preconditions for the operations inside the function are upheld. Mixing these two meanings can
be confusing, so the `unsafe_op_in_unsafe_fn` lint has been introduced and enabled by default
since edition 2024 to warn against that and require explicit unsafe blocks even inside `unsafe fn`.

See the [Rustonomicon](../../unsafe-rust/the-rustonomicon.md) and the [Reference](../../language/unsafety/unsafe-operations.md) for more information.

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L2029).
