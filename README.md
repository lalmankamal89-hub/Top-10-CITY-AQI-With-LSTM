# AQI LSTM-Attention — Streamlit deployment package

## Files
- `app.py` — Streamlit dashboard for the 10 cities listed in the supplied notebook.
- `requirements.txt` — Python dependencies for Streamlit Community Cloud.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud
1. Extract this ZIP file.
2. Upload the two files (`app.py` and `requirements.txt`) to a GitHub repository.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Select **Create app**, choose the repository and branch, and set the main file path to `app.py`.
5. Deploy.

## Important model limitation
The supplied notebook defines and trains a Bidirectional LSTM + Attention model on randomly generated synthetic arrays, but it does not save a trained model or a feature scaler. Its city dashboard code is also commented out and generates illustrative values from fixed city baselines. Therefore, this deployment package reproduces the notebook's dashboard concept as a working Streamlit demo; it does **not** claim to run the trained LSTM model or provide live/official AQI forecasts.

To deploy genuine LSTM forecasts, the project still needs a real historical AQI dataset, a saved model, the exact preprocessing/scaler, and matching input features. The app must then be connected to those artifacts.
