# Model Size Guide

This page explains common model terms for beginners.

## A cautious first-choice table

Use this as a starting point, not a performance promise. The exact result depends on the model family, quantization, context length, available memory, storage speed, and what else is running on the Mac.

| Mac memory | Conservative starting point | What to expect |
| --- | --- | --- |
| 8 GB | Very small models, usually around 2B–4B | Keep expectations modest; close other heavy apps and use shorter conversations. |
| 16 GB | Small models, often around 4B–8B | A practical beginner range for many local experiments. |
| 24 GB | Small-to-medium models, often around 7B–14B | More room for longer context, but speed still varies by model and settings. |
| 32 GB or more | More model and context options | Larger models may be possible, but memory size alone does not guarantee a smooth experience. |

Before downloading, check the model's download size and leave free space for macOS and other apps. Start smaller if you are unsure; moving to a larger model later is easier than filling the disk with a model you cannot use comfortably.

## What does 4B or 8B mean?

The letter B usually means billion parameters.

A 4B model has about 4 billion parameters. An 8B model has about 8 billion parameters.

Larger models can be more capable, but they usually need more memory, more disk space, and more time to run.

## What is quantization?

Quantization is a way to make a model smaller and easier to run.

Simple idea:

- Q4 is usually smaller and lighter.
- Q5 is often a balance.
- Q8 is usually larger and heavier.

This is not an absolute rule. Different model families behave differently.

## Why are model files so large?

The model file contains the data needed for the AI to generate answers. That data can be several gigabytes.

Downloading an app is not enough. The model is the heavy part.

## What is token speed?

Token speed is often shown as tokens per second.

For a beginner, it simply means how fast the model is producing text.
