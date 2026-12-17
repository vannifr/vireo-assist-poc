---
status: accepted
date: 2026-12-17
---
# 0001: Use TF-IDF retrieval for the proof of concept

## Context and problem statement

The demo must run without an embeddings API or network, with six short fictional articles.

## Considered options

TF-IDF (scikit-learn); embeddings with a vector store; keyword search only.

## Decision outcome

TF-IDF with word bigrams.

## Consequences

Runs offline and is deterministic; quality on paraphrases and other languages is weak and the confidence threshold is not calibrated (BACKLOG BL-02). Replace with embeddings for production.
