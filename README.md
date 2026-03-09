# Handwritten Digit Recognition using CNN

## Overview

This project implements a **Handwritten Digit Recognition system** using a Convolutional Neural Network (CNN). The model is trained on the MNIST dataset to accurately classify handwritten digits from **0 to 9**.

A simple drawing interface allows users to draw a digit and receive a prediction from the trained model.

---

## Dataset

The model is trained using the MNIST dataset, which contains:

* 60,000 training images
* 10,000 testing images
* 28×28 grayscale images of handwritten digits (0–9)

---

## Technologies Used

* Python
* TensorFlow / Keras
* NumPy
* OpenCV
* Tkinter (for GUI)
* Pillow

---

## Project Structure

```
mnist-digit-recognition
│
├── train_model.py        # Script to train the CNN model
├── digit_ui.py           # GUI application to draw and predict digits
├── digit_model.h5        # Trained CNN model
└── README.md             # Project documentation
```

---

## Model Architecture

The CNN model consists of:

* Convolution Layer (32 filters)
* Max Pooling Layer
* Convolution Layer (64 filters)
* Max Pooling Layer
* Flatten Layer
* Dense Layer (64 neurons)
* Output Layer (10 neurons, Softmax)

The model is trained using the **Adam optimizer** and **Sparse Categorical Crossentropy loss**.

---

## Training Results

* accuracy: 0.9941 - loss: 0.0180 - val_accuracy: 0.9888 - val_loss: 0.0356
---

## How to Run the Project

### 1. Clone the Repository

```
git clone https://github.com/yourusername/mnist-digit-recognition.git
```

### 2. Navigate to the Project Folder

```
cd mnist-digit-recognition
```

### 3. Install Dependencies

```
pip install tensorflow numpy pillow opencv-python
```

### 4. Train the Model

```
python idk.py
```

### 5. Run the Digit Recognition UI

```
python ui.py
```

---

## How It Works

1. The CNN model is trained on the MNIST dataset.
2. The trained model is saved locally.
3. The user draws a digit in the GUI canvas.
4. The drawing is converted into a 28×28 grayscale image.
5. The trained model predicts the digit.

---

## Applications

* Optical Character Recognition (OCR)
* Educational tools
* Digitizing handwritten documents
* Banking check processing systems

---

## Future Improvements

* Web interface using Flask
* Real-time prediction
* Model deployment online
* Support for multi-digit recognition

---

## Author

Yoganasree S
