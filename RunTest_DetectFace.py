import boto3
import io
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import Label, StringVar, Frame
from time import sleep
import random

# AWS clients
rekognition = boto3.client('rekognition', region_name='us-east-1') 
dynamodb = boto3.client('dynamodb', region_name='us-east-1')

# Load image and prepare it for Rekognition
image_path = "xyz.jpg"
image = Image.open(image_path) 
stream = io.BytesIO()
image.save(stream, format="JPEG")
image_binary = stream.getvalue()

# Initialize GUI window 
window = tk.Tk()
window.title("Face Recognition Results")
window.geometry("600x500") 
window.configure(bg="black")

# Message variable for dynamic text 
message = StringVar()
message.set("Starting face recognition...")
label = Label(window, textvariable=message, font=("Helvetica", 14), fg="white", bg="black", wraplength=500)
label.pack(pady=20)

# Image label (initially hidden)
img_label = Label(window, bg="black")

# Colors for dynamic effects
background_colors = ["#ff9999", "#66b3ff", "#99ff99", "#ffcc99", "#c2c2f0", "#ffb3e6"]
text_colors = ["white", "black"]

def random_color():
    return random.choice(background_colors), random.choice(text_colors)

def search_faces():
    try:
        # Call Rekognition to search faces response 
        response = rekognition.search_faces_by_image(
            CollectionId='facial_collection',
            Image={'Bytes': image_binary}
        )
        
        # Display results if matches are found
        if response['FaceMatches']:
            for match in response['FaceMatches']: 
                face_id = match['Face']['FaceId']
                confidence = match['Face']['Confidence']
                
                # Show initial match details
                bg_color, text_color = random_color()
                frame = Frame(window, width=500, height=50, bg=bg_color)
                frame.pack(pady=10)
                
                message.set(f"Match found! FaceId: {face_id}, Confidence: {confidence:.2f}%")
                label.config(fg=text_color, bg=bg_color)
                window.update() 
                sleep(1.5)
                
                # Lookup the person's name in DynamoDB 
                face = dynamodb.get_item(
                    TableName='faceimage', 
                    Key={'RekognitionId': {'S': face_id}}
                )
                
                # Show the image and name if a match is found in DynamoDB
                if 'Item' in face:
                    person_name = face['Item']['FullName']['S'] 
                    message.set(f"The face identified is: {person_name}")
                    
                    # Load and display the image only after identifying the person 
                    img_for_display = image.resize((250, 250)) # Resize for display
                    photo = ImageTk.PhotoImage(img_for_display) 
                    img_label.config(image=photo)
                    img_label.image = photo
                    img_label.pack(pady=10) 
                    label.config(fg="white", bg="black")
                    
                    window.update() 
                    sleep(1.5)
                else:
                    message.set("No match found in person lookup.")
                    label.config(fg="red", bg="black")
                    window.update() 
                    sleep(1.5)
                
                # Fade out effect
                for i in range(20, 255, 10):
                    fade_color = f'#{i:02x}{i:02x}{i:02x}' 
                    frame.config(bg=fade_color)
                    window.update()
                    sleep(0.1) 
                frame.destroy()
        else:
            # No matches in the collection
            message.set("No faces matched in the collection.") 
            label.config(fg="red", bg="black")
            window.update()
            
    except Exception as e:
        # Display error in red
        message.set(f"Error: {str(e)}") 
        label.config(fg="red", bg="black")
        window.update()

# Run search_faces function after GUI loads
window.after(1000, search_faces) 
window.mainloop()
