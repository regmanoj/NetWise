import React, { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import Certificate from "../components/Certificate";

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

const CertificateViewPage: React.FC = () => {
  const [certificateData, setCertificateData] = useState<CertificateData | null>(
    null
  );
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const { certificateId } = useParams<{ certificateId: string }>();
  const navigate = useNavigate();

  useEffect(() => {
    const fetchCertificate = async () => {
      if (!certificateId) {
        setError("Certificate ID is required");
        setLoading(false);
        return;
      }

      try {
        setLoading(true);
        setError(null);

        const response = await fetch(
          `http://localhost:5000/api/certificates/${certificateId}`,
          {
            method: "GET",
            credentials: "include",
          }
        );

        if (!response.ok) {
          if (response.status === 404) {
            throw new Error("Certificate not found");
          }
          throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        setCertificateData(data.certificate);
      } catch (err) {
        console.error("Error fetching certificate:", err);
        setError(
          err instanceof Error ? err.message : "Failed to load certificate"
        );
      } finally {
        setLoading(false);
      }
    };

    fetchCertificate();
  }, [certificateId]);

  const handleBack = () => {
    navigate("/certificates");
  };

  if (loading) {
    return (
      <div className="certificate-view-page">
        <div className="loading-container">
          <div className="loading-spinner">
            <div className="spinner"></div>
            <p>Loading certificate...</p>
          </div>
        </div>
      </div>
    );
  }

  if (error || !certificateData) {
    return (
      <div className="certificate-view-page">
        <div className="error-container">
          <h1>Certificate Not Found</h1>
          <p>{error || "The requested certificate could not be found."}</p>
          <button onClick={handleBack}>Back to Certificates</button>
        </div>
      </div>
    );
  }

  return (
    <div className="certificate-view-page">
      <Certificate
        certificateData={certificateData}
        onBack={handleBack}
      />
    </div>
  );
};

export default CertificateViewPage; 