import pandas as pd
from pathlib import Path
from dataclasses import dataclass

def dataTowers():
    dir = Path(__file__).resolve().parent

    df = pd.read_csv(dir / 'towers.csv')

    @dataclass
    class Tower:
        name: str
        damage: int
        projectileLenght: int
        projectileSpeed: int
        attackSpeed: float
        healthPoints: int

    towers = []

    for tower in range(len(df)):
        towerModel = Tower(
            df.iloc[tower]['name'],
            int(df.iloc[tower]['damage']),
            int(df.iloc[tower]['projectileLenght']),
            int(df.iloc[tower]['projectileSpeed']),
            int(df.iloc[tower]['attackSpeed']),
            int(df.iloc[tower]['healthPoints'])
        )

        towers.append(towerModel)

    return towers