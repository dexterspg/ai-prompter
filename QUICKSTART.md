# Quick Start Guide

## How to Run the Application

### Prerequisites
Make sure you have completed the initial setup from SETUP.md

### Step-by-Step Instructions

#### Terminal 1 - Backend Server

```bash
cd /home/user/ai-prompter/backend
source venv/bin/activate
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Keep this terminal running!**

#### Terminal 2 - Frontend Server (Open a NEW terminal)

```bash
cd /home/user/ai-prompter/frontend
npm run dev
```

You should see:
```
VITE ready in XXX ms
➜  Local:   http://localhost:5173/
```

**Keep this terminal running!**

### Using the Application

1. **Open your browser** and go to: `http://localhost:5173`

2. **Upload an Excel file**:
   - Drag and drop an Excel file (.xlsx or .xls)
   - Or click "Choose File" button

3. **View your data**:
   - The data table will appear automatically
   - Switch between sheets if your file has multiple sheets

4. **Ask AI about your data**:
   - Click the "Ask AI" button in the top-right corner
   - A sidebar will slide in from the right
   - Type your question in the prompt box
   - Click send or press Enter

### Troubleshooting

#### Upload Not Working

**Symptoms**: Error message when uploading file

**Solutions**:
1. Make sure backend is running (check Terminal 1)
2. Verify the file is .xlsx or .xls format
3. Check browser console (F12 → Console tab) for errors
4. Restart both backend and frontend

#### Sidebar Not Appearing

**Symptoms**: "Ask AI" button doesn't show or sidebar doesn't open

**Solutions**:
1. Make sure file upload completed successfully
2. Check that the data table is visible
3. Look for the "Ask AI" button in the top-right header
4. Click the button to open the sidebar
5. Check browser console for JavaScript errors

#### AI Analysis Not Working

**Symptoms**: Error when sending prompts to AI

**Solutions**:
1. Add your OpenAI API key to `backend/.env`:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```
2. Restart the backend server (Ctrl+C and run `python main.py` again)
3. Verify you have credits in your OpenAI account
4. Check backend terminal for error messages

#### Port Already in Use

**Backend (port 8000)**:
```bash
# Find and kill the process
lsof -ti:8000 | xargs kill -9
```

**Frontend (port 5173)**:
Vite will automatically use the next available port (5174, 5175, etc.)

### Testing Checklist

- [ ] Backend running on port 8000
- [ ] Frontend running on port 5173
- [ ] Browser opens to http://localhost:5173
- [ ] Can upload Excel file
- [ ] Data table displays
- [ ] "Ask AI" button appears
- [ ] Sidebar opens when clicked
- [ ] Can type prompts
- [ ] AI responds to prompts

### Example Questions to Ask AI

Once you have uploaded data, try these prompts:

- "What are the main trends in this data?"
- "Summarize the key statistics"
- "Are there any outliers or unusual values?"
- "What columns have the most missing data?"
- "Calculate the average of column X"
- "What insights can you provide about this dataset?"

### Stopping the Application

1. In Terminal 1 (backend): Press `Ctrl+C`
2. In Terminal 2 (frontend): Press `Ctrl+C`

---

## Quick Reference

| Component | Command | Port |
|-----------|---------|------|
| Backend | `python main.py` | 8000 |
| Frontend | `npm run dev` | 5173 |

**Need more help?** See `SETUP.md` for detailed installation instructions.
