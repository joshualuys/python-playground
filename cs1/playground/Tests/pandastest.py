import pandas as pd

cars = {
    'model': ['Cybertruck', 'Polo', 'Lamborgini'],
    'quantity': [2, 1, 5]
}

myvar = pd.Series(cars['quantity'], index = cars['model'])
print(myvar)