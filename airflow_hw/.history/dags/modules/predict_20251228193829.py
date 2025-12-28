import os
import pandas as pd
import dill
import json
from datetime import datetime

# Берем путь из того, что прописали в DAG
path = os.environ.get('PROJECT_PATH', '.')

def predict():
    # Загружаем модель
    model_path = f'{path}/data/models/cars_pipe_202206151746.pkl'
    with open(model_path, 'rb') as file:
        model = dill.load(file)

    results = []
    test_path = f'{path}/data/test'

    for file_name in os.listdir(test_path):
        if file_name.endswith('.json'):
            with open(f'{test_path}/{file_name}') as f:
                data = json.load(f)
            
            df = pd.DataFrame([data])
            prediction = model.predict(df)

            results.append(pd.DataFrame({
                'car_id': df['id'],
                'pred': prediction
            }))

    final_df = pd.concat(results, ignore_index=True)
    

    out_dir = f'{path}/data/predictions'
    if not os.path.exists(out_dir):
        os.makedirs(out_dir)
        
    final_df.to_csv(f'{out_dir}/preds_{datetime.now().strftime("%Y%m%d%H%M")}.csv', index=False)