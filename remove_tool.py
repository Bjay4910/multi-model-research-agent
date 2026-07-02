import json
with open('updatedlangchain/research_agent.ipynb', 'r') as f:
    nb = json.load(f)

for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'code':
        source = cell.get('source', [])
        in_groq = False
        new_source = []
        for line in source:
            if 'groq_agent = create_react_agent(' in line:
                in_groq = True
            elif in_groq and (line.strip() == ')' or line.strip() == '),'):
                in_groq = False
            elif 'gemini_agent =' in line or 'claude_agent =' in line:
                in_groq = False
            
            if in_groq and 'tools=[search_web]' in line:
                line = line.replace('tools=[search_web]', 'tools=[]')
            
            new_source.append(line)
        cell['source'] = new_source

with open('updatedlangchain/research_agent.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)

print("Removed tools for groq_agent")
