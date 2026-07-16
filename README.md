# 🛡 Smart Camera Video Analytics Platform

A real-time AI-powered video analytics platform that processes CCTV/IP camera streams, performs object detection and tracking, stores live analytics, and provides a real-time monitoring dashboard.

---

## 📌 Project Overview

This project simulates a production-grade intelligent surveillance system capable of:

- 🎥 Processing live video streams
- 🤖 Detecting people and vehicles using YOLOv8
- 🎯 Tracking objects using ByteTrack
- ⚡ Streaming events through Apache Kafka
- 🗄 Storing live state in Redis
- 💾 Persisting analytics in PostgreSQL
- 🌐 Serving APIs and dashboards using FastAPI
- 📊 Displaying live analytics using WebSockets

---

## 🚀 Features

- Real-time object detection
- Multi-service architecture
- Kafka-based streaming pipeline
- Object tracking with ByteTrack
- Live dashboard
- REST APIs
- WebSocket live updates
- Redis caching
- PostgreSQL storage
- Dockerized services
- Camera analytics
- Live object analytics

---

## 🛠 Tech Stack

| Category | Technology |
|-----------|------------|
| Language | Python 3.12 |
| Web Framework | FastAPI |
| AI Model | YOLOv8 |
| Tracking | ByteTrack |
| Computer Vision | OpenCV |
| Messaging | Apache Kafka |
| Cache | Redis |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Validation | Pydantic |
| Deployment | Docker |
| Dashboard | HTML, CSS, JavaScript |

---

## 🏗 System Architecture

```text
                IP Camera
                    │
                    ▼
          Producer Service (OpenCV)
                    │
                    ▼
         Kafka Topic: video_frames
                    │
                    ▼
        Detector Service (YOLOv8)
                    │
                    ▼
         Kafka Topic: detections
                    │
                    ▼
      Tracker Service (ByteTrack)
                    │
                    ▼
     Kafka Topic: tracked_objects
                    │
                    ▼
          Storage Service
          ┌───────────────┐
          ▼               ▼
       Redis        PostgreSQL
          │               │
          └───────┬───────┘
                  ▼
             FastAPI API
                  │
         REST + WebSocket
                  │
                  ▼
          Analytics Dashboard
```

---

## 📂 Project Structure

```text
Smart_Video_Analytics/

├── api/
├── detector/
├── producer/
├── tracker/
├── storage/
├── shared/
├── static/
├── templates/
├── sample_videos/
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## 📡 Kafka Topics

| Topic | Description |
|--------|-------------|
| video_frames | Raw video frames |
| detections | YOLO detection results |
| tracked_objects | ByteTrack tracking results |

---

## 📊 REST APIs

| Endpoint | Description |
|-----------|-------------|
| GET /tracks/live | Live tracked objects |
| GET /analytics/summary | Overall analytics |
| GET /analytics/cameras | Camera status |
| GET /dashboard | Dashboard UI |
| WS /ws/tracks | Live WebSocket updates |

---

## ⚙ How to Run

### 1. Clone Repository

```bash
git clone <repository-url>
cd Smart_Video_Analytics
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Start Docker

```bash
docker compose up -d
```

---

### 4. Start Services

Producer

```bash
python -m producer.producer
```

Detector

```bash
python -m detector.detector
```

Tracker

```bash
python -m tracker.service
```

Storage

```bash
python -m storage.service
```

API

```bash
uvicorn api.main:app --reload
```

---

## 📈 Dashboard

Open

```
http://localhost:8000/dashboard
```

Swagger

```
http://localhost:8000/docs
```

---

## 🎯 Skills Demonstrated

- Computer Vision
- Real-Time Streaming
- Microservices
- Kafka
- Redis
- PostgreSQL
- FastAPI
- REST APIs
- WebSockets
- Docker
- AI Deployment
- System Design

---

## 🔮 Future Improvements

- Multi-camera support
- Zone monitoring
- Intrusion detection
- Crowd density estimation
- Vehicle counting
- Kubernetes deployment
- AWS deployment
- Grafana monitoring
- Authentication & Authorization

---

## 👨‍💻 Author

Developed as an end-to-end Computer Vision & Distributed Systems project to demonstrate production-ready AI engineering skills.