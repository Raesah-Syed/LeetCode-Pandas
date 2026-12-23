import pandas as pd

def type_of_triangle(triangles: pd.DataFrame) -> pd.DataFrame:

    def classify(row):
        a, b, c = row['A'], row['B'], row['C']

        if a + b <= c or a + c <= b or b + c <= a:
            return 'Not A Triangle'

        elif a == b == c:
            return 'Equilateral'

        elif a == b or b == c or a == c:
            return 'Isosceles'

        else:
            return 'Scalene'

    return pd.DataFrame({
        'triangle_type': triangles.apply(classify, axis=1)
    })