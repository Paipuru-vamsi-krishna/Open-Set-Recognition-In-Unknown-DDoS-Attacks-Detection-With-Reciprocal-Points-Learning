# Open-Set Recognition in Unknown DDoS Attacks Detection With Reciprocal Points Learning
## 📌 Project Overview

Distributed Denial of Service (DDoS) attacks are one of the most serious threats in modern cybersecurity. Traditional detection systems mainly focus on known attack patterns, making them ineffective against unknown or zero-day DDoS attacks.

This project proposes an advanced Open-Set Recognition framework using Reciprocal Points Learning (RPL) to detect both known and unknown DDoS attacks. The system leverages machine learning algorithms such as Passive Aggressive Classifier, Random Forest, and Decision Tree to analyze network traffic features and classify malicious behavior accurately.

## 📄 Abstract

The detection of Distributed Denial of Service (DDoS) attacks remains a critical cybersecurity challenge, especially with the emergence of unknown attack patterns. This project introduces a novel approach using Reciprocal Points Learning for Open-Set Recognition in DDoS detection. By integrating Passive Aggressive, Random Forest, and Decision Tree classifiers, the system analyzes network traffic features such as flow duration, packet characteristics, and statistical metrics.
The proposed framework successfully differentiates normal network behavior from both known and unknown DDoS attacks, enhancing robustness and reliability. Experimental evaluation on a comprehensive dataset demonstrates high accuracy and effectiveness, contributing to proactive and adaptive cybersecurity defense mechanisms.

## 🎯 Objectives

Detect both known and unknown DDoS attacks

Implement Open-Set Recognition using Reciprocal Points Learning

Improve detection accuracy in dynamic threat environments

Analyze network traffic features for anomaly detection

Build a scalable and robust cybersecurity solution

## ❗ Problem Statement

Existing DDoS detection systems struggle to identify novel and unknown attack patterns, as they rely heavily on predefined signatures. This project addresses the challenge by proposing an Open-Set Recognition framework using Reciprocal Points Learning combined with machine learning algorithms to enhance detection accuracy and reliability against evolving cyber threats.

## 🚀 Motivation

Rapid increase in unknown and zero-day DDoS attacks

Limitations of traditional IDS and signature-based systems

Need for adaptive, intelligent, and proactive cybersecurity solutions

Growing importance of machine learning in network security

## 🧠 Algorithms Used

Passive Aggressive Classifier (PAC)
Suitable for real-time and online learning, adapts quickly to new attack patterns.

Random Forest
Handles high-dimensional data and improves robustness against noise and outliers.

Decision Tree
Enables fast and interpretable classification of network traffic.

Additional Models (Referenced in Study)

XGBoost

Support Vector Machine (SVM)

Convolutional Neural Network (CNN)

## 🏗️ System Architecture

The system follows a client-server architecture:

User uploads network traffic datasets

System performs feature extraction

Models are trained using Reciprocal Points Learning

Open-set recognition identifies known and unknown attacks

Results are displayed to the user via web interface

(Refer to UML, Use Case, Class, Sequence, Activity, Deployment, ER, and DFD diagrams in the project documentation.)

## 🧩 Modules Description
### 🔹 System Module

Dataset Management

Data Segmentation (Train/Test split)

Model Training

Predictive Analysis

Open-Set Recognition

### 🔹 User Module

User Registration

Authentication

Dataset Upload

Dataset Review

Model Selection

Prediction Results Visualization

## 🖥️ Software Requirements

Operating System: Windows 7 / 8 / 10

Programming Language: Python 3.6+

Frontend: HTML, CSS, Bootstrap, JavaScript

Backend Framework: Flask

Database: MySQL

IDE: PyCharm / VS Code

Server: XAMPP

Libraries:

Pandas

NumPy

Flask

MySQL Connector

OS

smtplib

## 💻 Hardware Requirements

Processor: Intel i5 or above

RAM: Minimum 8 GB

Hard Disk: 160 GB

Input Devices: Keyboard, Mouse

Display: Any standard monitor


## 📊 Dataset
The dataset consists of network traffic data, including:

Flow duration

Packet size and count

Statistical flow metrics

(Dataset can be included locally or linked externally depending on deployment.)

## 🖼️ Output Screens
Home Page

User Registration

User Login

Dataset View

Model Selection

Prediction Result Page
## ✅ Advantages
Detects unknown DDoS attacks

Robust open-set recognition framework

High accuracy and adaptability

Suitable for real-world dynamic environments

Proactive cybersecurity defense approach

## 🔮 Future Enhancements
Integration of deep learning models (CNN, RNN)

Real-time detection using online learning

Reinforcement learning for adaptive defense

Improved feature selection techniques

Large-scale deployment support

## 📌 Conclusion
The proposed Reciprocal Points Learning framework provides an effective and reliable solution for detecting both known and unknown DDoS attacks. By leveraging machine learning classifiers and open-set recognition, the system significantly enhances cybersecurity defenses against evolving threats. This project demonstrates strong potential for real-world application in modern network security systems.





























