# AI Excel Analyzer

An AI-powered Excel data analysis application with a modern web interface.

## Features

- **Excel Upload**: Upload and parse Excel files (.xlsx, .xls)
- **AI Analysis**: Use AI to analyze and query your Excel data
- **Side Drawer Interface**: Interactive AI prompting interface
- **Data Visualization**: View your Excel data in a clean table format

## Tech Stack

### Backend
- Python 3.8+
- FastAPI
- pandas for Excel processing
- OpenAI API for AI analysis

### Frontend
- Vue.js 3
- Vite
- Tailwind CSS
- Axios for API calls

## Installation

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the backend directory:
```
OPENAI_API_KEY=your_openai_api_key_here
```

Run the backend:
```bash
uvicorn main:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

## Usage

1. Start the backend server (default: http://localhost:8000)
2. Start the frontend development server (default: http://localhost:5173)
3. Open your browser and navigate to the frontend URL
4. Upload an Excel file
5. Use the AI drawer to ask questions about your data

## API Endpoints

- `POST /api/upload` - Upload Excel file
- `POST /api/analyze` - Analyze data with AI prompt
- `GET /api/data/{file_id}` - Get uploaded file data

## License

MIT
