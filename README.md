# SmartShield – AI Mobile Security Threat Analyzer

**Project ID:** SIC 2.0-22  
**Domain:** Cybersecurity  
**ML technique:** Isolation Forest (unsupervised anomaly detection)

## What this prototype does

SmartShield accepts a CSV of smartphone activity measurements and flags records
that look unusual compared with normal patterns learned during training.

It is an educational prototype. It does not access or monitor a real phone,
detect malware directly, or confirm a cyberattack.

## Project structure

```text
SmartShield/
├── data/
│   └── mobile_security_data.csv
├── model/
│   └── train_model.py
├── app.py
├── preprocessing.py
├── requirements.txt
└── README.md
```

The trained model and evaluation report will be created in the `model/` folder
when you run the training command.

## Setup in VS Code (Windows)

1. Extract the SmartShield ZIP file.
2. Open VS Code.
3. Select **File → Open Folder** and choose the extracted `SmartShield` folder.
4. Open **Terminal → New Terminal**.
5. Create a virtual environment if you do not already have one:

   ```bash
   python -m venv venv
   ```

6. Activate it:

   ```bash
   venv\Scripts\activate
   ```

7. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

8. Train the model:

   ```bash
   python model/train_model.py
   ```

9. Start the application:

   ```bash
   streamlit run app.py
   ```

10. Streamlit will display a local URL in the terminal. Open it in your browser.

## macOS activation

Use `source venv/bin/activate` instead of the Windows activation command.

## Dataset columns

| Column | Description |
|---|---|
| failed_logins | Failed login count |
| network_activity | Relative network activity measurement |
| app_install_count | Recent app installation count |
| permission_changes | Permission change count |
| background_activity | Relative background activity measurement |
| risk_label | Synthetic label: normal or suspicious |

The included dataset is randomly generated synthetic demonstration data.
It is not collected from real phones and should not be represented as real-world
security evidence.

## Training approach

The training script fits Isolation Forest using only rows labelled `normal`.
It then evaluates predictions against the synthetic labels for demonstration.
Because this is synthetic data, its evaluation metrics do not demonstrate
real-world performance.

## Troubleshooting

- If `python` is not recognized, check your Python installation and PATH.
- If a package is missing, activate the virtual environment and run
  `pip install -r requirements.txt` again.
- If the app says the model is missing, run `python model/train_model.py`.
- If the CSV is rejected, check that all five required feature columns exist
  and contain numeric values.

## Next improvements

1. Test with an independent, documented public dataset.
2. Add better validation and explainability.
3. Explore safe, permission-based Android data collection as a separate phase.
4. Calibrate any risk categories using real validation data.
