import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider, CssBaseline } from '@mui/material';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { theme } from './styles';
import Layout from './components/Layout';
import {
  DocumentRequestPage,
  ExceptionKanbanPage,
  DashboardPage,
  MaterialManagementPage,
  DeadlineManagementPage,
  ArchivePage,
  ApiDebugPage,
} from './pages';

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: 1,
      refetchOnWindowFocus: false,
    },
  },
});

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <ThemeProvider theme={theme}>
        <CssBaseline />
        <BrowserRouter>
          <Routes>
            <Route path="/" element={<Layout />}>
              <Route index element={<Navigate to="/dashboard" replace />} />
              <Route path="dashboard" element={<DashboardPage />} />
              <Route path="document-requests" element={<DocumentRequestPage />} />
              <Route path="materials" element={<MaterialManagementPage />} />
              <Route path="deadlines" element={<DeadlineManagementPage />} />
              <Route path="exceptions" element={<ExceptionKanbanPage />} />
              <Route path="archive" element={<ArchivePage />} />
              <Route path="debug" element={<ApiDebugPage />} />
            </Route>
          </Routes>
        </BrowserRouter>
      </ThemeProvider>
    </QueryClientProvider>
  );
}

export default App;
