---
title: Deployment
description: Deploy ARQ0N in production environments
---

# Deployment

ARQ0N supports multiple deployment strategies for different environments
and scales.

## Docker

The recommended way to deploy ARQ0N in production. Multi-stage builds
with CPU and GPU (NVIDIA CUDA, AMD ROCm) variants.

[:octicons-arrow-right-24: Docker deployment](docker.md)

## systemd (Linux)

Run ARQ0N as a managed system service on Linux servers.

[:octicons-arrow-right-24: systemd setup](systemd.md)

## launchd (macOS)

Register ARQ0N as a launch agent on macOS.

[:octicons-arrow-right-24: launchd setup](launchd.md)

## API Server

Run ARQ0N as an OpenAI-compatible HTTP server via `arq0n serve`.

[:octicons-arrow-right-24: API server guide](api-server.md)
