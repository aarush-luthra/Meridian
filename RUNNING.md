# Running and Testing Meridian

This guide explains how to set up, run, and test the Meridian project.

## Prerequisites

- Python 3.13+
- Node.js & npm
- Docker & Docker Compose

## Backend Setup

1.  **Start the Database**:
    From the project root, run:
    ```bash
    docker-compose up -d
    ```

2.  **Install Dependencies**:
    Navigate to the `backend` directory and install the required packages:
    ```bash
    cd backend
    pip install -r requirements.txt
    ```

3.  **Configure Environment**:
    Create a `.env` file in the `backend` directory (you can copy `.env.example` as a starting point).
    ```bash
    cp .env.example .env
    ```

4.  **Run the Server**:
    From the `backend` directory, start the FastAPI server:
    ```bash
    uvicorn app.main:app --reload
    ```
    The API will be available at `http://127.0.0.1:8000`.

5.  **Seed Demo Data**:
    To populate the database with sample data, run:
    ```bash
    python3 seed_demo.py
    ```

## Frontend Setup

1.  **Install Dependencies**:
    Navigate to the `frontend` directory and install the packages:
    ```bash
    cd frontend
    npm install
    ```

2.  **Run the Development Server**:
    Start the Vite server:
    ```bash
    npm run dev
    ```
    The frontend will be available at `http://localhost:5173`.

## Testing

### Backend Tests
Run tests using `pytest` from the `backend` directory:
```bash
export PYTHONPATH=$PYTHONPATH:.
pytest
```

### Frontend Tests
Run tests using `vitest` from the `frontend` directory:
```bash
npm run test
```
