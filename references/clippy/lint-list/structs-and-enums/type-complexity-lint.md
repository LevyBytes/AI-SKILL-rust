# `clippy::type_complexity` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: usage of very complex types that might be better factored into `type` definitions

## What it does

Checks for types used in structs, parameters and `let`
declarations above a certain complexity threshold.

## Why is this bad?

Too complex types make the code less readable. Consider
using a `type` definition to simplify them.

## Example

```rust,no_run
# use std::rc::Rc;
struct PointMatrixContainer {
    matrix: Rc<Vec<Vec<Box<(u32, u32, u32, u32)>>>>,
}

fn main() {
    let point_matrix: Vec<Vec<Box<(u32, u32, u32, u32)>>> = vec![
        vec![
            Box::new((1, 2, 3, 4)),
            Box::new((5, 6, 7, 8)),
        ],
        vec![
            Box::new((9, 10, 11, 12)),
        ],
    ];

    let shared_point_matrix: Rc<Vec<Vec<Box<(u32, u32, u32, u32)>>>> = Rc::new(point_matrix);

    let container = PointMatrixContainer {
        matrix: shared_point_matrix,
    };

    // ...
}
```

Use instead:

## Example

```rust,no_run
# use std::rc::Rc;
type PointMatrix = Vec<Vec<Box<(u32, u32, u32, u32)>>>;
type SharedPointMatrix = Rc<PointMatrix>;

struct PointMatrixContainer {
    matrix: SharedPointMatrix,
}

fn main() {
    let point_matrix: PointMatrix = vec![
        vec![
            Box::new((1, 2, 3, 4)),
            Box::new((5, 6, 7, 8)),
        ],
        vec![
            Box::new((9, 10, 11, 12)),
        ],
    ];

    let shared_point_matrix: SharedPointMatrix = Rc::new(point_matrix);

    let container = PointMatrixContainer {
        matrix: shared_point_matrix,
    };

    // ...
}
```

## Configuration

- [`type-complexity-threshold`](../../configuration/lint-configuration/size-and-complexity-limits/function-type-and-trait-bound-limits.md#type-complexity-threshold): The maximum complexity a type can have (default: `250`)

Source: [`types/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/types/mod.rs#L291).
