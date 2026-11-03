# AuraLang Language Specification v0.1

This document defines the official specification for the AuraLang language, version 0.1. All compiler and runtime implementations must conform to this specification.

---

## 1. Lexical Rules

- **Comments**: Single-line comments start with `//`.
- **Identifiers**: Must start with an alphabetic character or `_`, followed by any number of alphanumeric characters or `_`.
- **String Literals**: Enclosed in double quotes (`"`). Escape sequences are not supported in v0.1.
- **Numeric Literals**:
    - **Integers**: A sequence of digits (e.g., `123`).
    - **Floats**: A sequence of digits containing a single decimal point (e.g., `123.45`).
- **Whitespace**: Spaces, tabs, and newlines are used to separate tokens.

---

## 2. Keywords

The following are reserved keywords and may not be used as identifiers:

`module`, `import`, `pub`, `fn`, `let`, `if`, `else`, `match`, `while`, `for`, `in`, `break`, `continue`, `return`, `struct`, `entity`, `enum`, `trait`, `impl`, `true`, `false`, `nil`

---

## 3. Operators and Precedence

Operators are listed from lowest to highest precedence.

| Precedence | Operator | Associativity | Description |
|---|---|---|---|
| 1 | `=` | Right | Assignment |
| 2 | `||` | Left | Logical OR |
| 3 | `&&` | Left | Logical AND |
| 4 | `==`, `!=` | Left | Equality |
| 5 | `<`, `>`, `<=`, `>=` | Left | Comparison |
| 6 | `+`, `-` | Left | Additive |
| 7 | `*`, `/` | Left | Multiplicative |
| 8 | `!`, `-` | Right | Unary (Logical NOT, Negation) |
| 9 | `.` | Left | Field Access / Method Call |
| 10 | `::` | Left | Namespace Resolution |

---

## 4. Types

- **Primitive Types**:
    - `Int`: A 64-bit signed integer.
    - `Float`: A 64-bit floating-point number.
    - `String`: A UTF-8 encoded string.
    - `Bool`: A boolean value (`true` or `false`).
- **Collection Types**:
    - `List<T>`: An ordered, growable list of elements of type `T`.
    - `Map<K, V>`: A key-value hash map.
    - `Set<T>`: A collection of unique elements of type `T`.
- **User-Defined Types**: Structs, Entities, and Enums.

---

## 5. Core Language Features

For each feature, a stability score is provided:
- **Stable**: The API and behavior are considered final for v0.1.
- **Experimental**: The feature is included but may have breaking changes before the final release.
- **Undefined**: The syntax is reserved, but the semantics are not yet defined.

### 5.1 Modules, Visibility, and Imports

- **Stability**: Stable
- **Description**: Code can be organized into modules. The `pub` keyword makes a declaration visible outside its module. The `import` keyword brings symbols from other modules into scope.

- **Valid Example**:
  ```aura
  // file: my_math.aura
  module my_math;
  pub fn add(a: Int, b: Int) -> Int {
      return a + b;
  }

  // file: main.aura
  module main;
  import my_math;
  fn main() {
      let result = my_math::add(2, 3);
  }
  ```
- **Invalid Example**:
  ```aura
  // Accessing a non-public function.
  let result = my_math::internal_add(2, 3); // COMPILE ERROR
  ```

### 5.2 Functions

- **Stability**: Stable
- **Description**: Reusable blocks of code with parameters and optional return values.

- **Valid Example**:
  ```aura
  fn greet(name: String) {
      println("Hello, " + name);
  }
  ```
- **Invalid Example**:
  ```aura
  fn greet(name) {} // COMPILE ERROR: Missing type annotation.
  ```

### 5.3 Structs and Entities

- **Stability**: Stable
- **Description**: Composite data types. `entity` is an alias for `struct` in v0.1, with no special behavior.

- **Valid Example**:
  ```aura
  struct Point { x: Int, y: Int }
  let p = Point { x: 10, y: 20 };
  println(p.x.toString());
  ```
- **Invalid Example**:
  ```aura
  let p = Point { x: 10 }; // COMPILE ERROR: Missing field 'y'.
  ```

### 5.4 Enums and Match

- **Stability**: Stable
- **Description**: Enums define a type with a fixed set of variants. `match` provides exhaustive pattern matching on enum variants.

- **Valid Example**:
  ```aura
  enum Direction { North, South, East, West }
  let dir = Direction::East;
  match dir {
      Direction::North => println("Going North"),
      Direction::South => println("Going South"),
      _ => println("Going sideways") // Wildcard is required for exhaustive match
  }
  ```
- **Invalid Example**:
  ```aura
  match dir {
      Direction::North => println("Going North")
  } // COMPILE ERROR: Match is not exhaustive.
  ```

### 5.5 Traits and Implementations

- **Stability**: Experimental
- **Description**: Traits define shared behavior. `impl` blocks provide the implementation of a trait for a specific type.

- **Valid Example**:
  ```aura
  trait Serializable {
      fn serialize() -> String;
  }
  impl Serializable for Point {
      fn serialize() -> String {
          return "Point data";
      }
  }
  ```
- **Invalid Example**:
  ```aura
  impl Serializable for Point {
      // COMPILE ERROR: Missing implementation for `serialize`.
  }
  ```

### 5.6 Generics

- **Stability**: Experimental
- **Description**: Allows writing code that is not specific to a particular data type. Supported for structs, traits, and functions.

- **Valid Example**:
  ```aura
  struct Box<T> { value: T }
  let b = Box<Int> { value: 123 };
  ```
- **Invalid Example**:
  ```aura
  let b = Box { value: 123 }; // COMPILE ERROR: Missing generic parameter.
  ```

### 5.7 Control Flow

- **Stability**: Stable
- **Description**: `if/else`, `while`, `for`, `break`, `continue`.

- **Valid Example**:
  ```aura
  let i = 0;
  while i < 10 {
      i = i + 1;
      if i == 5 { continue; }
      if i == 8 { break; }
  }
  ```
- **Invalid Example**:
  ```aura
  break; // COMPILE ERROR: `break` outside of a loop.
  ```

---

## 6. Features Excluded from v0.1

The following features are explicitly **out of scope** for the v0.1 specification to ensure a focused and stable release. They may be considered for future versions.

- **Advanced Concurrency**: `Actors`, `Fibers`, `async`/`await`. While a concurrency story is vital, it will be designed in a dedicated v0.2 proposal.
- **Enterprise Integrations**: `Kafka`, `JWT`, `ORM`. These are library-level concerns and should not be part of the core language spec.
- **FFI**: No foreign function interface will be formally specified in v0.1.
- **Metaprogramming**: Macros or any form of compile-time code generation are not included.
- **Distributed Runtime**: The v0.1 runtime is single-process.
- **AI/ML Features**: No special syntax or libraries for artificial intelligence.
