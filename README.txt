python -m venv .venv; 
.venv\Scripts\python -m pip install --upgrade pip; 
.venv\Scripts\pip install -r my_agent\requirements.txt


Follow 
https://mirror-feeling-d80.notion.site/Tour-of-LangGraph-Studio-1bd808527b17807eb995da7fe824a281

https://mirror-feeling-d80.notion.site/Debugging-with-LangGraph-Studio-1c0808527b1780deacd3ed218423c040



uvx --refresh --from "langgraph-cli[inmem]" --with-editable . --python 3.11 langgraph dev

uvx --refresh --from "langgraph-cli[inmem]" --with-editable . --python 3.11 langgraph dev --config ..\langgraph.json

uvx --refresh --from "langgraph-cli[inmem]" --with-editable my_agent --python 3.11 langgraph dev --config "C:\Users\Rakesh\vscode_projects\langgraph-example\langgraph.json"




& C:/Users/Rakesh/vscode_projects/langgraph-example/.venv/Scripts/Activate.ps1
uvx --refresh --from "langgraph-cli[inmem]" --with-editable my_agent --python 3.11 langgraph dev --config "C:\Users\Rakesh\vscode_projects\langgraph-example\langgraph.json"