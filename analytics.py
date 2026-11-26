import csv
from pathlib import Path
from functools import lru_cache

@lru_cache(maxsize=1)
def passenger_data():
    with (Path(__file__).parent / 'data' / 'titanic.csv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    return [dict(id=int(r['PassengerId']), survived=int(r['Survived']), pclass=int(r['Pclass']), sex=r['Sex'], age=float(r['Age']) if r['Age'] else None, fare=float(r['Fare']) if r['Fare'] else None, sibsp=int(r['SibSp']), parch=int(r['Parch']), embarked=r['Embarked'] or None, cabin=bool(r['Cabin'])) for r in rows]
