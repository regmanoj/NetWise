import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import HomePage from "./pages/HomePage";
import QuizPage from "./pages/QuizPage";
import QuizSelectionPage from "./pages/QuizSelectionPage";
import AuthPage from "./pages/AuthPage";
import CertificatesPage from "./pages/CertificatesPage";
import CertificateViewPage from "./pages/CertificateViewPage";
import { AuthProvider } from "./contexts/AuthContext";
import "./App.css";

function AppRoutes() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/auth" element={<AuthPage />} />
        <Route path="/quiz" element={<QuizSelectionPage />} />
        <Route path="/quiz/:categoryId" element={<QuizPage />} />
        <Route path="/certificates" element={<CertificatesPage />} />
        <Route path="/certificates/:certificateId" element={<CertificateViewPage />} />
      </Routes>
    </Router>
  );
}

function App() {
  return (
    <AuthProvider>
      <AppRoutes />
    </AuthProvider>
  );
}

export default App;
