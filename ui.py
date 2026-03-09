import tkinter as tk
from PIL import ImageGrab
import numpy as np
import cv2
import tensorflow as tf

model = tf.keras.models.load_model("digit_model.h5")

def predict_digit():
    
    x = root.winfo_rootx() + canvas.winfo_x()
    y = root.winfo_rooty() + canvas.winfo_y()
    
    x1 = x + canvas.winfo_width()
    y1 = y + canvas.winfo_height()

    img = ImageGrab.grab().crop((x,y,x1,y1))
    img = img.resize((28,28))
    img = img.convert('L')

    img = np.array(img)
    img = cv2.bitwise_not(img)

    img = img/255.0
    img = img.reshape(1,28,28,1)

    prediction = model.predict(img)
    digit = np.argmax(prediction)

    label.config(text="Prediction: " + str(digit))

def clear_canvas():
    canvas.delete("all")

root = tk.Tk()
root.title("Digit Recognizer")

canvas = tk.Canvas(root,width=200,height=200,bg="white")
canvas.pack()

label = tk.Label(root,text="Draw a digit",font=("Arial",18))
label.pack()

btn_predict = tk.Button(root,text="Predict",command=predict_digit)
btn_predict.pack()

btn_clear = tk.Button(root,text="Clear",command=clear_canvas)
btn_clear.pack()

def draw(event):
    x,y = event.x,event.y
    r=8
    canvas.create_oval(x-r,y-r,x+r,y+r,fill="black")

canvas.bind("<B1-Motion>",draw)

root.mainloop()