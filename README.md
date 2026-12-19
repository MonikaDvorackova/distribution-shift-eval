# Distribution Shift Evaluation

[![CI](https://github.com/MonikaDvorackova/distribution-shift-eval/actions/workflows/ci.yml/badge.svg)](https://github.com/MonikaDvorackova/distribution-shift-eval/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg)](LICENSE)

## Overview

Computes accuracy and Brier score separately by split and subgroup. Includes a tiny illustrative prediction fixture; it is not a research benchmark. Add dataset adapters and preserve the benchmark-defined splits. WILDS is one suitable external benchmark for real-world distribution shifts.

## Quickstart

```sh
python3 main.py
```

## Verification

```sh
python3 -m unittest discover -v
```

## Scope and limitations

Illustrative fixture, not a validated benchmark.

## Portfolio

Part of the [engineering prototype collection](https://github.com/MonikaDvorackova/MonikaDvorackova/blob/main/ENGINEERING.md).
