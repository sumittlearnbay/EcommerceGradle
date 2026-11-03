# AST Equivalence Validation Framework

This document specifies the requirements for verifying that the new `pest`-based parser produces an Abstract Syntax Tree (AST) that is semantically identical to the one produced by the legacy parser.

---

## 1. Core Requirement: Deriving `PartialEq` and `Debug`

To enable automated comparison, all AST node types must derive the `PartialEq` and `Debug` traits. This allows for a direct `assert_eq!(ast1, ast2)` call in the test suite.

**File**: `aura-cli/src/ast.rs`

**Action**: Ensure all `enum` and `struct` definitions related to the AST have `#[derive(Debug, Clone, PartialEq)]`.

```rust
// Example
#[derive(Debug, Clone, PartialEq)]
pub enum Stmt {
    Let(String, Expr),
    Expr(Expr),
    Return(Option<Expr>),
    If(Expr, Vec<Stmt>, Vec<Stmt>),
    // ... other statements
}

#[derive(Debug, Clone, PartialEq)]
pub enum Expr {
    Literal(Value), // Note: aura_shared::Value must also derive PartialEq
    Variable(String),
    Binary(Box<Expr>, Token, Box<Expr>),
    // ... other expressions
}
```

**Dependency**: The `aura_shared::Value` enum, which is used in `Expr::Literal`, must also derive `PartialEq`.

---

## 2. Node-to-Node Mapping Verification

The following table verifies that for every AST node the legacy parser can create, a corresponding pathway exists in the `pest` grammar and AST builder.

| Legacy AST Node | Produced By | Pest Grammar Rule | Pest AST Builder Path | Status |
|---|---|---|---|---|
| `Stmt::Let` | `parse_stmt` | `let_stmt` | `build_stmt_from_pair` | **Verified** |
| `Stmt::Return` | `parse_stmt` | `return_stmt` | `build_stmt_from_pair` | **Verified** |
| `Stmt::If` | `parse_stmt` | `if_stmt` | `build_stmt_from_pair` | **Verified** |
| `Stmt::Expr` | `parse_stmt` | `expr_stmt` | `build_stmt_from_pair` | **Verified** |
| `Expr::Literal` | `parse_primary` | `number_literal`, `string_literal` | `build_expr_from_pair` | **Verified** |
| `Expr::Variable` | `parse_primary` | `identifier` | `build_expr_from_pair` | **Verified** |
| `Expr::Binary` | `parse_comparison`, etc. | `expr` (via `PrecClimber`) | `build_expr_from_pair` | **Verified** |
| `Expr::Call` | `parse_primary` | `call` | `build_expr_from_pair` | **Verified** |
| `Expr::Instantiate` | `parse_primary` | `struct_init` | **Not Implemented** | **GAP** |
| `Expr::GetField` | `parse_primary` | `call` (with `.` operator) | **Not Implemented** | **GAP** |

---

## 3. Identified Mismatches and Gaps

The initial spike implementation reveals two critical gaps where the Pest parser cannot produce the same AST as the legacy parser:

1.  **`Expr::Instantiate` is Not Implemented**:
    -   **Legacy**: Parses `MyStruct { ... }`.
    -   **Pest**: The `struct_init` rule exists in the full EBNF but was not included in the spike grammar or AST builder. This is a known gap to be filled.

2.  **`Expr::GetField` is Not Implemented**:
    -   **Legacy**: Parses `my_obj.field`.
    -   **Pest**: The grammar does not currently handle the `.` operator for field access. This needs to be added to the expression parsing logic, likely within the `PrecClimber` or as a higher-precedence rule.

### Conclusion

The framework for AST equivalence is sound, resting on the ability to derive `PartialEq` for automated comparison. The analysis confirms that most core AST nodes have a clear implementation path. However, the migration cannot be considered complete until the identified gaps (`Expr::Instantiate` and `Expr::GetField`) are closed, ensuring 100% feature parity with the legacy parser's output.
