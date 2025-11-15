# Setup Guide for AI Excel Analyzer

This guide will help you set up and run the AI Excel Analyzer application.

## Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn
- OpenAI API key (for AI analysis features)

## Step 1: Clone the Repository

```bash
git clone <repository-url>
cd ai-prompter
```

## Step 2: Backend Setup

### 2.1 Navigate to Backend Directory

```bash
cd backend
```

### 2.2 Create Virtual Environment

```bash
python -m venv venv
```

### 2.3 Activate Virtual Environment

**On Linux/Mac:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

### 2.4 Install Dependencies

```bash
pip install -r requirements.txt
```

### 2.5 Configure Environment Variables

Create a `.env` file in the `backend` directory:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```
OPENAI_API_KEY=sk-your-actual-openai-api-key-here
BACKEND_PORT=8000
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

### 2.6 Run the Backend Server

```bash
uvicorn main:app --reload
```

The backend API will be available at `http://localhost:8000`

## Step 3: Frontend Setup

### 3.1 Navigate to Frontend Directory

Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
```

### 3.2 Install Dependencies

```bash
npm install
```

### 3.3 Run the Development Server

```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## Step 4: Using the Application

1. Open your browser and navigate to `http://localhost:5173`
2. Upload an Excel file (.xlsx or .xls)
3. View your data in the table
4. Click "Ask AI" to open the AI analysis drawer
5. Ask questions about your data or use the example prompts

## Troubleshooting

### Backend Issues

**Port Already in Use:**
If port 8000 is already in use, you can change it in the `.env` file:
```
BACKEND_PORT=8001
```

**Missing Dependencies:**
Make sure you're in the virtual environment and run:
```bash
pip install -r requirements.txt
```

**OpenAI API Errors:**
- Verify your API key is correct
- Check that you have credits in your OpenAI account
- Ensure the API key has the necessary permissions

### Frontend Issues

**Port Already in Use:**
The Vite dev server will automatically try a different port if 5173 is in use.

**Module Not Found:**
Delete `node_modules` and reinstall:
```bash
rm -rf node_modules
npm install
```

**CORS Errors:**
Make sure the backend is running and the CORS_ORIGINS in `.env` includes your frontend URL.

## Building for Production

### Backend

The FastAPI backend can be deployed using:
- Uvicorn with gunicorn
- Docker
- Cloud platforms (AWS, GCP, Azure, Heroku)

### Frontend

Build the frontend:
```bash
cd frontend
npm run build
```

The built files will be in the `dist` directory.

## Additional Configuration

### Changing AI Model

Edit `backend/utils/ai_service.py` to change the default model:

```python
def analyze_data(self, data_context: str, user_prompt: str, model: str = "gpt-4-turbo-preview"):
    # Change to "gpt-3.5-turbo" for faster, cheaper responses
```

### Adjusting Data Display Limits

Edit `backend/utils/excel_processor.py` to change how many rows are sent to the AI:

```python
def dataframe_to_context_string(df: pd.DataFrame, max_rows: int = 100):
    # Adjust max_rows as needed
```

## Security Notes

- Never commit your `.env` file with real API keys
- Use environment variables for all sensitive configuration
- Consider implementing rate limiting for production use
- Add authentication if deploying publicly

## Support

For issues and questions, please refer to the README.md or open an issue in the repository.
