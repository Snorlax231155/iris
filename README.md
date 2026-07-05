# IrisLens: Botanical Classification AI

A containerized machine learning classification service that predicts the species of an Iris flower (Setosa, Versicolor, Virginica) using physical measurements. Features an interactive, botanical-themed, glassmorphic GUI with dynamic probability charts.

## Project Structure

```
iris_predictor/
├── static/
│   ├── css/
│   │   └── style.css       # Botanical theme Vanilla CSS
│   ├── js/
│   │   └── main.js        # Form and probability chart rendering
│   └── index.html         # Dimension capture & classification panel
├── app.py                 # FastAPI backend endpoints
├── train_model.py         # Model training script
├── iris_model.joblib      # Trained model file
├── requirements.txt       # Python dependencies
├── Dockerfile             # Multi-stage production container setup
└── README.md              # Documentation
```

## Running Locally

### Option A: Standard Python Environment
1. **Navigate to the directory**:
   ```bash
   cd iris_predictor
   ```
2. **Activate the Virtual Environment**:
   ```bash
   source venv/bin/activate
   ```
3. **Train the Model** (optional, already done during setup):
   ```bash
   python train_model.py
   ```
4. **Start the API & Web Server**:
   ```bash
   uvicorn app:app --reload --port 8000
   ```
5. **Access the GUI**:
   Open [http://localhost:8000](http://localhost:8000) in your web browser.

---

### Option B: Docker Container
You can build and run the application in a local Docker container to verify the setup:

1. **Build the Docker Image**:
   ```bash
   docker build -t iris-lens-predictor .
   ```
2. **Run the Container**:
   ```bash
   docker run -p 8000:8000 -e PORT=8000 iris-lens-predictor
   ```
3. **Access the GUI**:
   Open [http://localhost:8000](http://localhost:8000) in your web browser.

---

## Deploying to Render (With Docker)

To deploy this application on Render as a Docker web service:

1. **Create a New Web Service** on Render.
2. Connect your Git repository.
3. Configure the following service settings:
   - **Name**: `irislens-classifier` (or your choice)
   - **Environment**: `Docker` (Render automatically detects this if a Dockerfile is present)
   - **Root Directory**: `iris_predictor`
   - **Dockerfile Path**: `Dockerfile`
4. Click **Deploy Web Service**.
5. Render will build the container, execute the training step during compilation, expose the port dynamically using the `$PORT` environment variable, and host your service.
