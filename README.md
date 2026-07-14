# Smart Face Recognition System with AWS Rekognition and DynamoDB Integration

This project is a cloud-based face recognition system that integrates AWS services with a local graphical user interface (GUI) to deliver a seamless and efficient user experience.

Developed by: Safeeq Ahamed S and Ezhil Vendhan G.

## Overview

The system utilizes:
- **AWS Rekognition** for facial detection and recognition.
- **Amazon S3** for image storage.
- **Amazon DynamoDB** for storing metadata associated with faces.
- **Tkinter** to build an intuitive and dynamic GUI.
- **AWS Lambda** for automated face indexing when images are uploaded to S3.

## Files
- `Lambda_RekognitionCode.py`: An AWS Lambda function triggered by an S3 upload. It detects faces in the uploaded image, indexes them in an AWS Rekognition collection, and stores the `FaceId` and the person's `FullName` in a DynamoDB table.
- `BulkFacePictureUploadToS3_with_Metadata.py`: A local script to bulk upload known faces to the S3 bucket (`facialimagescollection`) with the `FullName` as object metadata.
- `RunTest_DetectFace.py`: A local application with a Tkinter GUI. It uploads a test image (`xyz.jpg`) to Rekognition, finds matching faces in the collection, retrieves the name from DynamoDB, and displays the result with dynamic visual effects.

## Prerequisites
- AWS CLI installed and configured (`aws configure`).
- Boto3 installed (`pip install boto3`).
- Pillow installed (`pip install pillow`).
