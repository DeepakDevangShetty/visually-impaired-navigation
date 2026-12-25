# Navigation assistance for visually impaired people

Built by team VelocityX for Kodikon 4.0, a national level hackathon.

Team: Deepak T B, Abhin Vaidya, Drupad B V, Sushmita Mudinur (Presidency University)

## The problem

Getting around outdoors on Indian streets is hard if you can't see vehicles, pedestrians, poles or where the path goes, and it often means depending on someone else.

## Computer vision (my part)

I handled the computer vision side, from collecting the data to training the detection model. The data was collected in Roboflow, alongside open source material from Kaggle. Training runs are in `trained_models/`. The final run (`train3`) used YOLOv8n for 50 epochs at 640 px with a batch size of 16, and its results and weights are in that folder. The datasets are too large for this repo.

## Voice and directions

`voice_navigation.py` is a tidied version of `Directional-pathfinding.ipynb`. It records a spoken destination, transcribes it with Whisper, finds an approximate location from the IP address, requests walking directions and speaks text aloud with gTTS. Set your own maps API key in `MAPS_API_KEY`.

## What we proposed

The slides (`VelocityX_Kodikon-4.0.pdf`) also describe a smart glass camera, path segmentation with U-Net, an LSTM to choose the next move, and audio or vibration cues. These are the design, and the code here doesn't join them together.

## Future ideas

Running on a Raspberry Pi or Jetson Nano, support for more Indian languages, and letting a family member follow the user's location.
