from datetime import datetime
import json
import pandas as pd

# Lê o arquivo de teste que virá do Gmail
df = pd.read_csv('dados_brutos/teste_serpro.csv', sep=';')

payload = {
    'generated_at': datetime.now().isoformat(),
    'total': float(df['valor'].sum()),
    'registros': df.to_dict(orient='records'),
}

with open('data.json', 'w', encoding='utf-8') as f:
  json.dump(payload, f, ensure_ascii=False, indent=2)
