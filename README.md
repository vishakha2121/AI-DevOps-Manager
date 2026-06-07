# 🤖 Enterprise AI DevOps Manager

[![Python Version](https://img.shields.io/badge/python-3.11+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18.2+-blue.svg)](https://reactjs.org)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

## 🚀 Overview

An **autonomous multi-agent AI system** for DevOps operations that **monitors, diagnoses, fixes, and deploys** solutions **without human intervention**.

### 🎯 Why This Project?

Traditional DevOps requires manual intervention for:
- 🔍 Monitoring logs and metrics (24/7 on-call rotations)
- 🧠 Root cause analysis (hours of debugging)
- 🔧 Fix generation (code changes, configuration updates)
- 🚀 Deployment (manual rollouts, rollbacks)

**This system automates ALL of this!**

---

## 🤖 The 4 Intelligent Agents

| Agent | Icon | Responsibility | Technology |
|-------|------|----------------|------------|
| **Monitoring Agent** | 🔍 | Scans logs, detects anomalies | Log Simulator, K8s Simulator |
| **Diagnosis Agent** | 🧠 | Finds root cause using AI | Google Gemini AI |
| **Fix Agent** | 🔧 | Generates automated patches | Gemini AI + Templates |
| **Deployment Agent** | 🚀 | Deploys fixes via CI/CD | CI/CD Simulator |

### 🔄 Agent Collaboration Flow


---

## ✨ Features

### Core Capabilities
- ✅ **Autonomous Decision Making** - Agents work without human input
- ✅ **Multi-Agent Collaboration** - Agents pass data and trigger each other
- ✅ **Real-time Monitoring** - Live log streaming and metrics
- ✅ **AI-Powered Diagnosis** - Gemini AI for intelligent analysis
- ✅ **Automated Fix Generation** - Smart patches for common issues
- ✅ **CI/CD Simulation** - Complete deployment pipeline
- ✅ **WebSocket Updates** - Real-time UI updates
- ✅ **Interactive Dashboard** - Beautiful React interface

### Technical Features
- ⚡ **FastAPI** backend with async support
- 🎨 **React** frontend with Tailwind CSS
- 🔌 **WebSocket** for live updates
- 🗄️ **SQLite** database (lightweight)
- 🐳 **Docker** support for easy deployment
- 📊 **Recharts** for beautiful visualizations
- 🤖 **Google Gemini AI** integration

---

## 📋 Prerequisites

- **Python 3.11+** - [Download](https://www.python.org/downloads/)
- **Node.js 18+** - [Download](https://nodejs.org/)
- **Git** - [Download](https://git-scm.com/)
- **Gemini API Key** - [Get free key](https://makersuite.google.com/app/apikey)

---

## 🛠️ Installation & Setup

### Method 1: Quick Setup (Windows)

```batch
# Clone the repository
git clone https://github.com/vishakha2121/AI-DevOps-Manager.git
cd AI-DevOps-Manager

# Backend setup
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# Edit .env and add your GEMINI_API_KEY

# Frontend setup (new terminal)
cd ../frontend
npm install
npm start

# Run backend (first terminal)
python run.py
