import nbformat

with open('updatedlangchain/research_agent.ipynb', 'r') as f:
    nb = nbformat.read(f, as_version=4)

for i, cell in enumerate(nb.cells):
    if cell.cell_type == 'code' and 'groq_agent = create_react_agent(' in cell.source:
        # We will replace the prompt for Groq
        new_source = cell.source.replace(
            'prompt="You are a helpful research assistant. Use web search to find accurate information and provide clear, concise answers.",',
            'prompt="You are a helpful research assistant. Use web search to find accurate information and provide clear, concise answers.\\nCRITICAL: When calling a tool, you MUST format the function call correctly. If using XML tags, ensure the syntax is <function=tool_name>{\\"arg\\": \\"value\\"}</function>. DO NOT forget the \'>\' after the function name.",'
        )
        nb.cells[i].source = new_source

with open('updatedlangchain/research_agent.ipynb', 'w') as f:
    nbformat.write(nb, f)

print("Notebook updated!")
