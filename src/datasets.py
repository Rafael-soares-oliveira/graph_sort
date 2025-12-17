from __future__ import annotations

import random
import string
from typing import Any
from dataclasses import dataclass


@dataclass
class DatasetConfig:
    seed: int = 42

    # volumes gerais
    baixo: int = 1_000
    alto: int = 0
    num_range: int = 0

    # strings
    min_len: int = 3
    max_len: int = 12

    def __post__init__(self):
        if self.alto <= 0:
            raise ValueError(
                f"Informar quantidade de dados a serem gerados para alto volume: {self.alto}"
            )

        if self.num_range <= 0:
            raise ValueError(f"Informar limite máximo para alto volume: {self.alto}")


def gerar_datasets(args: DatasetConfig) -> dict[str, list[Any]]:

    rng = random.Random(args.seed)

    def rand_word(min_len: int = args.min_len, max_len: int = args.max_len) -> str:
        k = rng.randint(min_len, max_len)
        return "".join(rng.choice(string.ascii_lowercase) for _ in range(k))

    datasets: dict[str, list[Any]] = {
        # Datasets de strings de baixo e alto volume
        "strings_baixo": [rand_word() for _ in range(args.baixo)],
        "strings_alto": [rand_word() for _ in range(args.alto)],
        # Datasets de números inteiros, float e misto de baixo e alto volume
        "int_baixo": [
            rng.randint(-args.num_range, args.num_range) for _ in range(args.baixo)
        ],
        "int_alto": [
            rng.randint(-args.num_range, args.num_range) for _ in range(args.alto)
        ],
        "float_baixo": [
            rng.uniform(-args.num_range, args.num_range) for _ in range(args.baixo)
        ],
        "float_alto": [
            rng.uniform(-args.num_range, args.num_range) for _ in range(args.alto)
        ],
        "misto_baixo": [
            (
                rng.randint(-args.num_range, args.num_range)
                if rng.random() < 0.5
                else rng.uniform(-args.num_range, args.num_range)
            )
            for _ in range(args.baixo)
        ],
        "misto_alto": [
            (
                rng.randint(-args.num_range, args.num_range)
                if rng.random() < 0.5
                else rng.uniform(-args.num_range, args.num_range)
            )
            for _ in range(args.alto)
        ],
    }

    return datasets


def counting_datasets(args: DatasetConfig):
    rng = random.Random(args.seed)
    max_range = args.num_range * 2

    return {
        "counting_baixo": [rng.randint(0, max_range) for _ in range(args.baixo)],
        "counting_alto": [rng.randint(0, max_range) for _ in range(args.alto)],
    }


def radix_datasets(args: DatasetConfig):
    rng = random.Random(args.seed)
    max_range = args.num_range * 2

    return {
        "radix_baixo": [rng.randint(0, max_range) for _ in range(args.baixo)],
        "radix_alto": [rng.randint(0, max_range) for _ in range(args.alto)],
    }


def bucket_datasets(args: DatasetConfig):
    rng = random.Random(args.seed)

    return {
        "bucket_baixo": [rng.random() for _ in range(args.baixo)],
        "bucket_alto": [rng.random() for _ in range(args.alto)],
    }
