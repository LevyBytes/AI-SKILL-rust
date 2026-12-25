# Options for bindings and initializers: `check-grouped-late-init`, `check-inconsistent-struct-field-initializers` and `matches-for-let-else`

## `check-grouped-late-init`

Whether to check for grouped late initializations from multiple `let` statements.

### Example

```rust
let a;
let b;
if true {
    a = 1;
    b = 2;
} else {
    a = 3;
    b = 4;
}
```

Use instead:

```rust
let (a, b) = if true {
    (1, 2)
} else {
    (3, 4)
};
```

**Default Value:** `true`

**Affected lints:**

* [`needless_late_init`](../../../lint-list/statements-and-bindings/needless-late-init-lint.md)

## `check-inconsistent-struct-field-initializers`

Whether to suggest reordering constructor fields when initializers are present.

Warnings produced by this configuration aren't necessarily fixed by just reordering the fields. Even if the
suggested code would compile, it can change semantics if the initializer expressions have side effects. The
following example [from rust-clippy#11846](https://github.com/rust-lang/rust-clippy/issues/11846#issuecomment-1820747924) shows how the suggestion can run into borrow check errors:

```rust
struct MyStruct {
    vector: Vec<u32>,
    length: usize
}
fn main() {
    let vector = vec![1,2,3];
    MyStruct { length: vector.len(), vector};
}
```

**Default Value:** `false`

**Affected lints:**

* [`inconsistent_struct_constructor`](../../../lint-list/structs-and-enums/inconsistent-struct-constructor-lint.md)

## `matches-for-let-else`

Whether the matches should be considered by the lint, and whether there should
be filtering for common types.

**Default Value:** `"WellKnownTypes"`

**Affected lints:**

* [`manual_let_else`](../../../lint-list/match-and-patterns/manual-let-else-lint.md)

Source: [`lint_configuration`](https://doc.rust-lang.org/1.100.1/clippy/lint_configuration.html#check-grouped-late-init).
