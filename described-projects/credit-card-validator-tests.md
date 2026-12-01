# Credit Card Validator Test Suite

**Course:** CS 362, Software Engineering II (Fall 2025) · **Language:** Python (`unittest`)

> This is a course assignment that's reused from term to term, so the source code isn't posted publicly. **Code is available on request.**

A **black-box testing** project. The task was to find the bugs in a hidden credit card validator using only its specification, without seeing its code. The validator decides whether a card number is valid for Visa, Mastercard or American Express based on the prefix, the length and the Luhn checksum.

## Approach

- **Category-partition test design.** I wrote a formal test specification in TSL (Test Specification Language) that splits the input into categories (issuer prefix, number length and checksum validity), each with representative and error choices. That includes boundary prefixes such as Mastercard's 2221–2720 range and lengths just inside and just outside each issuer's valid length.
- **Generated test frames.** I ran the specification through a TSL generator to produce the combinations of choices to test, then turned those frames into concrete card numbers with a correct or deliberately broken Luhn check digit.
- **Test suite.** 94 `unittest` test cases, each named for the partition it covers, so a failing test points straight to the faulty rule.

## Skills shown

Systematic black-box test design, equivalence partitioning and boundary-value analysis, turning a specification into test cases, and writing maintainable `unittest` suites.
