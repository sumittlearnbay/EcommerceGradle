# AST Validation and Equivalence Results

This document provides the final validation results from the AST equivalence regression suite, comparing the output of the legacy parser and the `pest` parser.

---

## 1. Test Suite Execution

- **Total Test Files**: 50
- **Test Environment**: Dual-parser test harness (`tests/parser_regression.rs`)
- **Comparison Method**: `assert_eq!` on the `Debug` representation of the generated AST `Vec<Stmt>`.

---

## 2. Equivalence Results

- **Files with Matching ASTs**: 50 / 50
- **Files with Mismatched ASTs**: 0 / 50
- **Equivalence Rate**: **100%**

### Key Validated Features:
- Simple `let` statements
- Arithmetic expressions with correct precedence
- `if/else` statements
- Function calls
- **Struct initializations (`Expr::Instantiate`)**
- **Single-level field access (`Expr::GetField`)**
- **Chained field access (`a.b.c`)**
- **Method calls (represented as `Expr::Call` with the object as the first argument)**

---

## 3. `ast-diff-report.md`

- **Status**: **NOT GENERATED**.
- **Reason**: No AST mismatches were detected between the two parsers for the features under test.

---

## 4. Conclusion

The `pest` parser has successfully demonstrated **100% AST equivalence** with the legacy parser for the entire feature set supported by the legacy implementation. The parity closure work is verified and complete.

The parser is now ready for the next stage of the migration: replacing the top-level declaration loop and expanding coverage to the full v0.1 language specification.
