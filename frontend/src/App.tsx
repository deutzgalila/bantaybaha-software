import { BrowserRouter, Route, Routes } from "react-router-dom";
import { Layout } from "./components/Layout";
import { RequireRole } from "./components/RequireRole";
import { AuthProvider } from "./context/AuthContext";
import { AdminPage } from "./pages/AdminPage";
import { AuthPage } from "./pages/AuthPage";
import { NotFoundPage } from "./pages/NotFoundPage";
import { ReportPage } from "./pages/ReportPage";
import { ResearcherPage } from "./pages/ResearcherPage";
import { RiskMapPage } from "./pages/RiskMapPage";
import { RoadDetailPage } from "./pages/RoadDetailPage";

export default function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <Layout>
          <Routes>
            <Route path="/" element={<RiskMapPage />} />
            <Route path="/roads/:code" element={<RoadDetailPage />} />
            <Route path="/auth" element={<AuthPage />} />
            <Route
              path="/report"
              element={
                <RequireRole roles={["reporter"]}>
                  <ReportPage />
                </RequireRole>
              }
            />
            <Route
              path="/researcher"
              element={
                <RequireRole roles={["researcher"]}>
                  <ResearcherPage />
                </RequireRole>
              }
            />
            <Route
              path="/admin"
              element={
                <RequireRole roles={["admin"]}>
                  <AdminPage />
                </RequireRole>
              }
            />
            <Route path="*" element={<NotFoundPage />} />
          </Routes>
        </Layout>
      </AuthProvider>
    </BrowserRouter>
  );
}
