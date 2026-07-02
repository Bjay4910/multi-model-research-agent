import json

with open('updatedlangchain/research_agent.ipynb', 'r') as f:
    nb = json.load(f)

for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'code':
        new_source = []
        for line in cell.get('source', []):
            new_source.append(line.replace('"claude-3-5-sonnet-20241022"', '"claude-sonnet-4-6"'))
        cell['source'] = new_source

with open('updatedlangchain/research_agent.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)
