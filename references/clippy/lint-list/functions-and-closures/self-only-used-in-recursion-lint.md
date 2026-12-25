# `clippy::self_only_used_in_recursion` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.92.0.

Message: self receiver only used to recursively call method can be removed

## What it does

Checks for `self` receiver that is only used in recursion with no side-effects.

## Why is this bad?

It may be possible to remove the `self` argument, allowing the function to be
used without an object of type `Self`.

## Example

```rust,no_run
struct Foo;
impl Foo {
    fn f(&self, n: u32) -> u32 {
        if n == 0 {
            1
        } else {
            n * self.f(n - 1)
        }
    }
}
# fn main() {
#     print!("{}", Foo.f(10));
# }
```

Use instead:

```rust,no_run
struct Foo;
impl Foo {
    fn f(n: u32) -> u32 {
        if n == 0 {
            1
        } else {
            n * Self::f(n - 1)
        }
    }
}
# fn main() {
#     print!("{}", Foo::f(10));
# }
```

## Known problems

Too many code paths in the linting code are currently untested and prone to produce false
positives or are prone to have performance implications.

In some cases, this would not catch all useless arguments.

```rust,no_run
struct Foo;
impl Foo {
    fn foo(&self, a: usize) -> usize {
        let f = |x| x;

        if a == 0 {
            1
        } else {
            f(self).foo(a)
        }
    }
}
```

For example, here `self` is only used in recursion, but the lint would not catch it.

List of some examples that can not be caught:

- binary operation of non-primitive types
- closure usage
- some `break` relative operations
- struct pattern binding

Also, when you recurse the function name with path segments, it is not possible to detect.

Source: [`only_used_in_recursion.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/only_used_in_recursion.rs#L89).
