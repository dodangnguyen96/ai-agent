
# Device Troubleshooting Agent

## Run Instructions

1. **Create and activate a Python virtual environment**:
   ```bash
   uv venv --python 3.12
   .venv/Scripts/activate
   ```

2. **Install dependencies**:
   ```bash
   uv pip install -U agno anthropic mcp 'fastapi[standard]' sqlalchemy
   ```

3. **Run the FastAPI application**:
   ```bash
   fastapi dev main.py
   ```

4. **Access the API**:
   - Open your browser and visit:  
     `http://localhost:8000/docs`

The agent will now be running and ready to process troubleshooting requests.

---

## Connect your AgentOS

Agno provides a web interface to connect to your AgentOS. Follow these steps to monitor, manage, and test your agent system:

1. Open [os.agno.com](http://os.agno.com) and sign in to your account.
2. Click on **“Add new OS”** in the top navigation bar.
3. Select **“Local”** to connect to a local AgentOS running on your machine.
4. Enter the endpoint URL of your AgentOS. The default is:
   ```
   http://localhost:8000
   ```
5. Give your AgentOS a descriptive name, like **“Development OS”** or **“Local 8000”**.
6. Click **“Connect”**.

Your AgentOS is now connected and ready for use in the Agno web interface. 

---
