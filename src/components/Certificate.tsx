import React, { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";

interface CertificateData {
  id: string;
  userId: string;
  competencyName: string;
  competencyId: string;
  overallCompetence: number;
  maxPossible: number;
  percentage: number;
  completionDate: string;
  certificateNumber: string;
  subCompetencies: Record<string, any>;
}

interface CertificateProps {
  certificateData?: CertificateData;
  onDownload?: () => void;
  onBack?: () => void;
}

const Certificate: React.FC<CertificateProps> = ({
  certificateData,
  onDownload,
  onBack,
}) => {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);

  if (!certificateData) {
    return (
      <div className="certificate-container">
        <div className="certificate-card">
          <h2>Certificate Not Found</h2>
          <p>The requested certificate could not be found.</p>
          <button onClick={() => navigate("/certificates")}>
            Back to Certificates
          </button>
        </div>
      </div>
    );
  }

  const handleDownload = async () => {
    if (onDownload) {
      onDownload();
      return;
    }

    setLoading(true);
    try {
      const response = await fetch(
        `http://localhost:5000/api/certificates/${certificateData.id}/download`,
        {
          method: "GET",
          credentials: "include",
        }
      );

      if (response.ok) {
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = `certificate-${certificateData.certificateNumber}.pdf`;
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
      } else {
        console.error("Failed to download certificate");
      }
    } catch (error) {
      console.error("Error downloading certificate:", error);
    } finally {
      setLoading(false);
    }
  };

  const handleBack = () => {
    if (onBack) {
      onBack();
    } else {
      navigate("/certificates");
    }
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
      month: "long",
      day: "numeric",
    });
  };

  return (
    <div className="certificate-container">
      <div className="certificate-card">
        <div className="certificate-header">
          <div className="certificate-logo">
            <h1>🏆</h1>
          </div>
          <h1 className="certificate-title">Certificate of Achievement</h1>
          <p className="certificate-subtitle">
            Digital Competency Assessment
          </p>
        </div>

        <div className="certificate-body">
          <div className="certificate-content">
            <p className="certificate-text">
              This is to certify that the participant has successfully completed
              the assessment for:
            </p>
            <h2 className="competency-name">{certificateData.competencyName}</h2>

            <div className="achievement-details">
              <div className="achievement-item">
                <span className="achievement-label">Overall Competence:</span>
                <span className="achievement-value">
                  {certificateData.percentage}%
                </span>
              </div>
              <div className="achievement-item">
                <span className="achievement-label">Competence Level:</span>
                <span className="achievement-value">
                  {getCompetenceLevel(certificateData.percentage)}
                </span>
              </div>
              <div className="achievement-item">
                <span className="achievement-label">Score:</span>
                <span className="achievement-value">
                  {certificateData.overallCompetence} out of{" "}
                  {certificateData.maxPossible} points
                </span>
              </div>
              <div className="achievement-item">
                <span className="achievement-label">Completion Date:</span>
                <span className="achievement-value">
                  {formatDate(certificateData.completionDate)}
                </span>
              </div>
              <div className="achievement-item">
                <span className="achievement-label">Certificate Number:</span>
                <span className="achievement-value">
                  {certificateData.certificateNumber}
                </span>
              </div>
            </div>

            <div className="sub-competencies-summary">
              <h3>Sub-Competency Performance:</h3>
              <div className="sub-competencies-grid">
                {Object.entries(certificateData.subCompetencies).map(
                  ([key, data]: [string, any]) => (
                    <div key={key} className="sub-competency-item">
                      <span className="sub-comp-title">{data.title}</span>
                      <span className="sub-comp-score">
                        {data.average_competence}/3
                      </span>
                    </div>
                  )
                )}
              </div>
            </div>

            <div className="certificate-footer">
              <p className="certificate-validity">
                This certificate is valid and can be verified through our
                platform.
              </p>
              <div className="certificate-signature">
                <div className="signature-line"></div>
                <p>Digital Competency Assessment Platform</p>
              </div>
            </div>
          </div>
        </div>

        <div className="certificate-actions">
          <button
            onClick={handleDownload}
            disabled={loading}
            className="download-button">
            {loading ? "Generating..." : "Download Certificate"}
          </button>
          <button onClick={handleBack} className="back-button">
            Back to Certificates
          </button>
        </div>
      </div>
    </div>
  );
};

export default Certificate; 