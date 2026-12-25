# Operations on boolean values

r[type.bool.expr]

r[type.bool.expr.intro]
When using certain operator expressions with a boolean type for its operands, they evaluate using the rules of [boolean logic](https://en.wikipedia.org/wiki/Boolean_algebra).

## Logical not

r[type.bool.expr.not]

| `b` | [`!b`](../../statements-and-expressions/expressions/operator-expressions/negation-operators.md) |
|- | - |
| `true` | `false` |
| `false` | `true` |

## Logical or

r[type.bool.expr.or]

| `a` | `b` | [`a \| b`](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md#arithmetic-and-logical-binary-operators) |
|- | - | - |
| `true` | `true` | `true` |
| `true` | `false` | `true` |
| `false` | `true` | `true` |
| `false` | `false` | `false` |

## Logical and

r[type.bool.expr.and]

| `a` | `b` | [`a & b`](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md#arithmetic-and-logical-binary-operators) |
|- | - | - |
| `true` | `true` | `true` |
| `true` | `false` | `false` |
| `false` | `true` | `false` |
| `false` | `false` | `false` |

## Logical xor

r[type.bool.expr.xor]

| `a` | `b` | [`a ^ b`](../../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md#arithmetic-and-logical-binary-operators) |
|- | - | - |
| `true` | `true` | `false` |
| `true` | `false` | `true` |
| `false` | `true` | `true` |
| `false` | `false` | `false` |

## Comparisons

r[type.bool.expr.cmp]

r[type.bool.expr.cmp.eq]

| `a` | `b` | [`a == b`](../../statements-and-expressions/expressions/operator-expressions/comparison-operators.md#comparison-operators) |
|- | - | - |
| `true` | `true` | `true` |
| `true` | `false` | `false` |
| `false` | `true` | `false` |
| `false` | `false` | `true` |

r[type.bool.expr.cmp.greater]

| `a` | `b` | [`a > b`](../../statements-and-expressions/expressions/operator-expressions/comparison-operators.md#comparison-operators) |
|- | - | - |
| `true` | `true` | `false` |
| `true` | `false` | `true` |
| `false` | `true` | `false` |
| `false` | `false` | `false` |

r[type.bool.expr.cmp.not-eq]

* `a != b` is the same as `!(a == b)`

r[type.bool.expr.cmp.greater-eq]

* `a >= b` is the same as `a == b | a > b`

r[type.bool.expr.cmp.less]

* `a < b` is the same as `!(a >= b)`

r[type.bool.expr.cmp.less-eq]

* `a <= b` is the same as `a == b | a < b`

Source: [`boolean`](https://doc.rust-lang.org/1.100.1/reference/types/boolean.html#operations-on-boolean-values).
