# TileArt Vision — Ottoman Tile Motif Recognition

TileArt Vision is a computer vision project that detects traditional Ottoman tile (çini) motifs in images using a fine-tuned YOLOv8 model, wrapped in a Streamlit web app. Upload a photo of a tile and the app identifies the motif and tells its story: symbolism, historical origin, and where it's typically seen.

## Screenshots

<table>
<tr>
<td align="center" width="33%"><b>1. Home</b><br><img src="screenshots/TileArt-1.png" width="260"></td>
<td align="center" width="33%"><b>2. Upload &amp; analyze</b><br><img src="screenshots/TileArt-3.png" width="260"></td>
<td align="center" width="33%"><b>3. Result</b><br><img src="screenshots/TileArt-2.png" width="260"></td>
</tr>
</table>

## Detected motifs

The model is trained to recognize four motif classes:

| Class | Motif |
|---|---|
| `lale` | Tulip — a central symbol in Ottoman tile art |
| `karanfil` | Carnation |
| `cintemani` | Çintemânî — a power/sovereignty symbol of Central Asian origin |
| `smbl` | Hyacinth |

## How it works

```mermaid
flowchart LR
    A[User uploads<br/>a tile image] --> B[Streamlit app<br/>app.py]
    B --> C[YOLOv8 inference<br/>runs/detect/train/weights/best.pt]
    C --> D[Detected motif classes<br/>+ confidence scores]
    D --> E[Cultural info lookup<br/>symbolism, history, locations]
    E --> F[Result cards<br/>rendered in the UI]
```

The Streamlit app (`app.py`) loads a YOLOv8 model fine-tuned on a 4-class tile motif dataset (`train_model.py`, see below). Each uploaded image is run through the model with `model.predict()`; every detected class is matched against a small dictionary of curated cultural content and rendered as a result card, with the model's confidence shown alongside it. `detect_model.py` provides the same detection step as a standalone CLI tool, independent of the web app.

## Project structure

```
.
├── app.py                          # Streamlit web app (upload an image, get motif detection + info)
├── train_model.py                  # Fine-tunes a YOLOv8 model on the tile dataset
├── detect_model.py                 # CLI script for running detection on a single image
├── data.yaml                       # YOLO dataset config (class names, split paths)
├── requirements.txt                # Python dependencies
├── screenshots/                    # Screenshots used in this README
├── README.dataset.txt              # Dataset export info (from Roboflow)
├── README.roboflow.txt             # Dataset license/attribution (from Roboflow)
└── runs/detect/train/weights/
    └── best.pt                     # Trained model weights used by app.py
```

## Getting started

### 1. Clone and install dependencies

```bash
git clone https://github.com/begumaLakus/TileArt-Vision-YOLOv8.git
cd TileArt-Vision-YOLOv8
python -m venv .venv
source .venv/bin/activate    # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run the web app

A trained model is already included in `runs/detect/train/weights/best.pt`, so you can run the app right away:

```bash
streamlit run app.py
```

Then open the local URL Streamlit prints, upload a tile image, and click **Analiz Et** to detect motifs.

### 3. Run detection from the command line

```bash
python detect_model.py path/to/image.jpg
```

Results are saved to `outputs/result/`.

### 4. (Optional) Retrain the model

The dataset used for training is **not included in this repository** to keep it lightweight. It is a public Roboflow dataset (543 source images, YOLOv8 annotation format, CC BY 4.0 license):

- Dataset: https://universe.roboflow.com/sevo/my-first-project-64ham

Download it in YOLOv8 format from the link above, extract it so you have `train/`, `valid/`, and `test/` folders alongside `data.yaml` (matching the paths in `data.yaml`), then run:

```bash
python train_model.py
```

This fine-tunes a YOLOv8n model (`yolov8n.pt`, downloaded automatically by `ultralytics` on first run) for 50 epochs and writes the results to `runs/detect/train/`.

## Tech stack

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) for object detection
- [Streamlit](https://streamlit.io/) for the web interface
- [Roboflow](https://roboflow.com/) for dataset annotation and export

## Dataset attribution

Dataset provided via Roboflow Universe by user `sevo`, licensed under CC BY 4.0. See `README.dataset.txt` and `README.roboflow.txt` for details.

## Team

- Begüm Alakuş
- Nisa Çibik
- Melike Arslan
- Şevval Başkan
- Berkce Cebeci

## License

The source code in this repository is licensed under the MIT License (see `LICENSE`). The dataset is licensed separately under CC BY 4.0 by its original author (see attribution above).
