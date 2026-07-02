import json

with open('updatedlangchain/research_agent.ipynb', 'r') as f:
    notebook = json.load(f)

for cell in notebook.get('cells', []):
    if cell.get('cell_type') == 'code':
        new_source = []
        for line in cell.get('source', []):
            new_source.append(line.replace('"llama-3.3-70b-versatile"', '"mixtral-8x7b-32768"'))
        cell['source'] = new_source

with open('updatedlangchain/research_agent.ipynb', 'w') as f:
    json.dump(notebook, f, indent=1)

print("Model updated to mixtral-8x7b-32768")
