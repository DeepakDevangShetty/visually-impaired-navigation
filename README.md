# Navigation assistance for visually impaired people

Built by team VelocityX for Kodikon 4.0, a national level hackathon. Model training runs date from October 2024. README last updated December 2026.

Team: Deepak T B, Abhin Vaidya, Drupad B V, Sushmita Mudinur (Presidency University)

## The problem

Getting around outdoors on Indian streets is hard if you can't see vehicles, pedestrians, poles or where the path goes, and it often means depending on someone else.

## Computer vision (my part)

I handled the computer vision side, from collecting the data to training the detection model. The data was collected in Roboflow, alongside open source material from Kaggle. The model detects four classes: road, footpath, pothole and shallow.

The final run (`train3`) used YOLOv8n for 50 epochs at 640 px with a batch size of 16. The weights are in [`train3/weights`](trained_models/segmentation_runs/detect/train3/weights). The datasets are too large for this repo.

## Results

These are early results from a hackathon prototype. At the best epoch (28) on the validation set:

| Precision | Recall | mAP50 | mAP50-95 |
| --- | --- | --- | --- |
| 0.84 | 0.05 | 0.08 | 0.06 |

Per class, from the precision-recall curve:

| Class | mAP50 |
| --- | --- |
| road | 0.12 |
| footpath | 0.08 |
| pothole | 0.07 |
| shallow | 0.04 |

Detection models don't have a single accuracy figure, and mAP50 (out of 1) is the closest summary. Precision looks high but recall is very low, so the model finds only around 5 in every 100 things it should. It isn't ready to guide anyone, and shouldn't be relied on for potholes or safety.

![Training and validation curves](trained_models/segmentation_runs/detect/train3/results.png)

![Precision-recall curve](trained_models/segmentation_runs/detect/train3/PR_curve.png)

![Normalised confusion matrix](trained_models/segmentation_runs/detect/train3/confusion_matrix_normalized.png)

![Sample predictions on validation images](trained_models/segmentation_runs/detect/train3/val_batch0_pred.jpg)

## Next steps for the model

A likely cause of the low scores is that the run was built from `yolov8n.yaml`, which suggests it trained from scratch, and 50 epochs is often too few for that without a lot of data. The next run should start from pretrained `yolov8n.pt` weights, after checking `data_config.yaml`, how consistently road and footpath were labelled, and how many pothole examples there are.

## Voice and directions

`voice_navigation.py` is a tidied version of `Directional-pathfinding.ipynb`. It records a spoken destination, transcribes it with Whisper, finds an approximate location from the IP address, requests walking directions and speaks text aloud with gTTS. Set your own maps API key in `MAPS_API_KEY`.

## What we proposed

The [slides](VelocityX_Kodikon-4.0.pdf) also describe a smart glass camera, path segmentation with U-Net, an LSTM to choose the next move, and audio or vibration cues. These are the design, and the code here doesn't join them together.

## Future ideas

Running on a Raspberry Pi or Jetson Nano, support for more Indian languages, and letting a family member follow the user's location.
