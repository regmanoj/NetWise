import React, { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";

interface CertificateSummary {
  id: string;
  competencyName: string;
  competencyId: string;
  percentage: number;
  completionDate: string;
  certificateNumber: string;
}

const CertificatesPage: React.FC = () => {
  const [certificates, setCertificates] = useState<CertificateSummary[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const navigate = useNavigate();
  const { user } = useAuth();

  useEffect(() => {
    const fetchCertificates = async () => {
      if (!user) {
        setError("Please log in to view your certificates");
        setLoading(false);
        return;
      }

      try {
        setLoading(true);
        setError(null);

        const response = await fetch("http://localhost:5000/api/certificates", {
          method: "GET",
          credentials: "include",
        });

        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        setCertificates(data.certificates || []);
      } catch (err) {
        console.error("Error fetching certificates:", err);
        setError("Failed to load certificates. Please try again.");
      } finally {
        setLoading(false);
      }
    };

    fetchCertificates();
  }, [user]);

  const handleViewCertificate = (certificateId: string) => {
    navigate(`/certificates/${certificateId}`);
  };

  const handleBackToHome = () => {
    navigate("/");
  };

  const getCompetenceLevel = (percentage: number) => {
    if (percentage >= 90) return "Expert";
    if (percentage >= 75) return "Advanced";
    if (percentage >= 60) return "Intermediate";
    if (percentage >= 40) return "Beginner";
    return "Novice";
  };

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString("en-US", {
      year: "numeric",
      month: "short",
      day: "numeric",
    });
  };

  if (loading) {
    return (
      <div className="certificates-page">
        <div className="certificates-container">
          <h1>Your Certificates</h1>
          <div className="loading-spinner">
            <div className="spinner"></div>
            <p>Loading your certificates...</p>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="certificates-page">
        <div className="certificates-container">
          <h1>Your Certificates</h1>
          <div className="error-message">
            <p>{error}</p>
            <button onClick={handleBackToHome}>Back to Home</button>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="certificates-page">
      <div className="certificates-container">
        <div className="certificates-header">
          <h1>🏆 Your Certificates</h1>
          <p>
            Congratulations on completing your digital competency assessments!
            Here are all your earned certificates.
          </p>
        </div>

        {certificates.length === 0 ? (
          <div className="no-certificates">
            <div className="no-certificates-icon">📜</div>
            <h2>No Certificates Yet</h2>
            <p>
              You haven't earned any certificates yet. Complete competency
              assessments to earn your first certificate!
            </p>
            <button onClick={handleBackToHome} className="primary-button">
              Start Assessment
            </button>
          </div>
        ) : (
          <div className="certificates-grid">
            {certificates.map((certificate) => (
              <div
                key={certificate.id}
                className="certificate-card"
                onClick={() => handleViewCertificate(certificate.id)}>
                <div className="certificate-card-header">
                  <div className="certificate-icon">🏆</div>
                  <div className="certificate-info">
                    <h3>{certificate.competencyName}</h3>
                    <p className="certificate-number">
                      #{certificate.certificateNumber}
                    </p>
                  </div>
                </div>

                <div className="certificate-card-body">
                  <div className="certificate-stats">
                    <div className="stat-item">
                      <span className="stat-label">Competence Level:</span>
                      <span className="stat-value">
                        {getCompetenceLevel(certificate.percentage)}
                      </span>
                    </div>
                    <div className="stat-item">
                      <span className="stat-label">Score:</span>
                      <span className="stat-value">
                        {certificate.percentage}%
                      </span>
                    </div>
                    <div className="stat-item">
                      <span className="stat-label">Completed:</span>
                      <span className="stat-value">
                        {formatDate(certificate.completionDate)}
                      </span>
                    </div>
                  </div>

                  <div className="competence-indicator">
                    <div className="competence-bar">
                      <div
                        className="competence-fill"
                        style={{
                          width: `${certificate.percentage}%`,
                          backgroundColor:
                            certificate.percentage >= 90
                              ? "#4CAF50"
                              : certificate.percentage >= 75
                              ? "#8BC34A"
                              : certificate.percentage >= 60
                              ? "#FFC107"
                              : certificate.percentage >= 40
                              ? "#FF9800"
                              : "#F44336",
                        }}></div>
                    </div>
                    <span className="competence-text">
                      {certificate.percentage}% Competence
                    </span>
                  </div>
                </div>

                <div className="certificate-card-footer">
                  <button className="view-certificate-btn">
                    View Certificate →
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}

        <div className="certificates-footer">
          <button onClick={handleBackToHome} className="back-button">
            ← Back to Home
          </button>
        </div>
      </div>
    </div>
  );
};

export default CertificatesPage; 