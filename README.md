# NetWise - Digital Competency Assessment Platform

A comprehensive digital competency assessment platform that helps users evaluate and improve their digital skills across five main competency areas.

## Features

### 🎯 Digital Competency Assessment
- **5 Main Competency Areas**: Information and Data Literacy, Communication and Collaboration, Digital Content Creation, Safety and Security, and Problem Solving
- **Interactive Assessments**: Self-evaluation using confidence scales (0-3)
- **Detailed Analysis**: Sub-competency breakdown with personalized insights
- **Learning Resources**: Curated resources to improve specific competencies

### 🏆 Certificate Generation
- **Automatic Certificate Creation**: Generate professional certificates upon assessment completion
- **PDF Download**: Download certificates as high-quality PDF files
- **Certificate Management**: View and manage all earned certificates
- **Unique Certificate Numbers**: Each certificate has a unique identifier for verification
- **Competence Levels**: Certificates display competence levels (Novice to Expert)

### 🔐 User Authentication
- **Secure Login/Registration**: User account management
- **Session Management**: Persistent authentication across sessions
- **Protected Routes**: Secure access to assessments and certificates

### 📱 Modern UI/UX
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile
- **Beautiful Gradients**: Modern visual design with smooth animations
- **Intuitive Navigation**: Easy-to-use interface with clear navigation

## Technology Stack

### Frontend
- **React 18** with TypeScript
- **Vite** for fast development and building
- **React Router** for navigation
- **CSS3** with modern styling and animations

### Backend
- **Flask** (Python) web framework
- **MongoDB** for data storage
- **JWT** for authentication
- **ReportLab** for PDF generation
- **CORS** enabled for cross-origin requests

## Getting Started

### Prerequisites
- Node.js (v16 or higher)
- Python (v3.8 or higher)
- MongoDB connection

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd net-wise
   ```

2. **Install frontend dependencies**
   ```bash
   npm install
   ```

3. **Install backend dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   - Set up MongoDB connection string
   - Configure JWT secret key

5. **Start the development servers**

   **Backend (Terminal 1):**
   ```bash
   cd backend
   python app.py
   ```

   **Frontend (Terminal 2):**
   ```bash
   npm run dev
   ```

6. **Access the application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:5000

## Usage

### Taking Assessments
1. **Register/Login** to your account
2. **Select a competency area** from the main dashboard
3. **Complete the assessment** by rating your confidence (0-3) for each question
4. **Review your results** with detailed sub-competency breakdown
5. **Generate a certificate** to showcase your achievement

### Managing Certificates
1. **View all certificates** from the navbar or assessment results
2. **Download certificates** as PDF files
3. **Track your progress** across different competency areas

## API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout

### Assessments
- `GET /api/competencies` - Get all competency areas
- `GET /api/competencies/<id>` - Get specific competency with questions
- `POST /api/analyse` - Submit assessment results

### Certificates
- `POST /api/certificates/generate` - Generate new certificate
- `GET /api/certificates` - Get user's certificates
- `GET /api/certificates/<id>` - Get specific certificate
- `GET /api/certificates/<id>/download` - Download certificate PDF

## Project Structure

```
net-wise/
├── src/
│   ├── components/
│   │   ├── Certificate.tsx          # Certificate display component
│   │   ├── Quiz.tsx                 # Assessment component
│   │   ├── Navbar.tsx               # Navigation component
│   │   └── ...
│   ├── pages/
│   │   ├── CertificatesPage.tsx     # Certificates listing page
│   │   ├── CertificateViewPage.tsx  # Individual certificate view
│   │   ├── QuizPage.tsx             # Assessment page
│   │   └── ...
│   └── contexts/
│       └── AuthContext.tsx          # Authentication context
├── backend/
│   ├── api/
│   │   ├── certificate_routes.py    # Certificate API endpoints
│   │   ├── auth_routes.py           # Authentication routes
│   │   └── routes.py                # Main API routes
│   ├── app.py                       # Flask application
│   └── requirements.txt             # Python dependencies
└── README.md
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Digital Competency Framework based on EU DigComp
- Modern UI/UX design principles
- Flask and React communities for excellent documentation
