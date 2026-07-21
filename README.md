# Zeller Congruence Calendar

A lightweight CLI tool written in Python to calculate the weekday for any date in history using Zeller's Congruence algorithm.

## Features

* Lightweight tool that relies on pure mathematics, no external libraries used, everything is computed directly in code.
* Fast, lightweight, and interactive CLI.

## How It Works

The tool utilizes Zeller's Congruence formula:

$$h = \left(q + \lfloor\frac{13(m+1)}{5}\rfloor + K + \lfloor\frac{K}{4}\rfloor + \lfloor\frac{J}{4}\rfloor - 2J\right) \pmod 7$$

## Demo

```
[+] Pure Mathematical Calendar    (Zeller's Congruence)
[+] Enter Day (e.g., 16): 4
[+] Enter Month (e.g., 5): 9
[+] Enter Year (e.g., 1956): 1998

[+] The date falls on a : Friday

[Program finished]
```

## Usage

```
git clone https://github.com/benrialamounir/zellers-congruence.git
cd zellers-congruence
python calendar.py
```
