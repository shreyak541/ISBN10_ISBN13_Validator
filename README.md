# ISBN-10 / ISBN-13 Validator

This Python script validates **ISBN-10** and **ISBN-13** codes, supports **conversion between ISBN-10 and ISBN-13**, and computes check digits.

---

## What Is an ISBN?

An **ISBN (International Standard Book Number)** is a unique identifier for books:  
- **ISBN-10** → 10 digits (may end with `X` for check digit = 10).  
- **ISBN-13** → 13 digits, using the **EAN-13** check method.  

They are used globally for cataloging and selling books.

**Examples:**  
- ISBN-10: `0-306-40615-2`  
- ISBN-10 with `X`: `0-8044-2957-X`  
- ISBN-13: `978-0306406157`  

---

## How It Works

1. Removes spaces and hyphens from input.  
2. Detects whether input is ISBN-10 or ISBN-13.  
3. Validation algorithms:  

   - **ISBN-10**:  
     ```
     Weighted sum = 10*d1 + 9*d2 + ... + 2*d9 + 1*d10
     Must be divisible by 11.
     ```
     - Last digit may be `X` (represents 10).  

   - **ISBN-13**:  
     ```
     Weighted sum = d1*1 + d2*3 + d3*1 + d4*3 + ...
     Must be divisible by 10.
     ```

4. If valid, offers conversion:  
   - ISBN-10 → ISBN-13 (prefix with `978` + new check digit).  
   - ISBN-13 → ISBN-10 (only if prefix is `978`).  

---

## Features

- Validates both **ISBN-10** and **ISBN-13**.  
- Computes check digits automatically.  
- Converts between ISBN-10 and ISBN-13 when possible.  
- Handles inputs with **spaces** or **hyphens**.  

---

## How to Run

Save the file as `isbn_10_13_validator.py` and run it:

```bash
python isbn_10_13_validator.py
