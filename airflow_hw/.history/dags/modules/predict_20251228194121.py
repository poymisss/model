import os
import pandas as pd
import dill
import json
from datetime import datetime

path = os.environ.get('PROJECT_PATH', '.')

def predict():
    with open(f'{path}/data/models/cars_pipe_202512281749.pkl', 'rb') as file:
        model = dill.load(file)

    results = []

    for file in os.listdir(f'{path}/data/test'):
        if file.endswith('.json'):
            with open(f'{path}/data/test/{file}') as f:
                data = json.load(f)
            

            df = pd.DataFrame([data])
            
            prediction = model.predict(df)

            temp_df = pd.DataFrame({
                'car_id': df['id'],
                'pred': prediction
            })
            results.append(temp_df)

    final_df = pd.concat(results, ignore_index=True)
        
    final_df.to_csv(f'{path}/data/predictions/preds_{datetime.now().strftime("%Y%m%d%H%M")}.csv', index=False)

if __name__ == '__main__':
    predict()