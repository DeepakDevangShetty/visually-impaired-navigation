# Navigation assistance for visually impaired people

Built by team VelocityX for Kodikon 4.0, a national level hackathon.

Team: Deepak T B, Abhin Vaidya, Drupad B V, Sushmita Mudinur (Presidency University)

## The problem

Getting around outdoors on Indian streets is hard if you can't see vehicles, pedestrians, poles or where the path goes, and it often means depending on someone else.

## Computer vision (my part)

I handled the computer vision side, from collecting the data to training the detection model. The data was collected in Roboflow, alongside open source material from Kaggle. The final run in our files (`train3`) used YOLOv8n for 50 epochs at 640 px with a batch size of 16. The datasets and weights aren't included in this repo.

## Voice and directions

`voice_navigation.py`, taken from our team notebook, covers:

- records a spoken destination and transcribes it with Whisper
- finds an approximate current location from the IP address
- requests walking directions from a maps API
- turns text into speech with gTTS

Set your own maps API key in `MAPS_API_KEY`. The script expects the Whisper model saved as `whisper_model(medium).pth`.

## What we proposed

The hackathon proposal also describes a smart glass camera, object detection with YOLO, path segmentation with U-Net, an LSTM to choose the next move, and audio or vibration cues. These are the design, and the script here doesn't join them together.

## Future ideas

Running on a Raspberry Pi or Jetson Nano, support for more Indian languages, and letting a family member follow the user's location.
