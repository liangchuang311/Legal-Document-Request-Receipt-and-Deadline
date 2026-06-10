import React from 'react';
import {
  Box,
  Container,
  Typography,
  Button,
  Grid,
  Card,
  CardContent,
  TextField,
  InputAdornment,
  Chip,
  Tabs,
  Tab,
} from '@mui/material';
import {
  Add as AddIcon,
  Search as SearchIcon,
  Refresh as RefreshIcon,
} from '@mui/icons-material';
import { DocumentRequestCard } from '../../components';
import { useAppStore } from '../../stores';
import { StatusEnum } from '../../types';

export const DocumentRequestPage: React.FC = () => {
  const { documentRequests, setDocumentRequests } = useAppStore();
  const [searchTerm, setSearchTerm] = React.useState('');
  const [statusFilter, setStatusFilter] = React.useState<string>('all');
  const [tabValue, setTabValue] = React.useState(0);

  const handleSearch = (e: React.ChangeEvent<HTMLInputElement>) => {
    setSearchTerm(e.target.value);
  };

  const handleStatusFilter = (status: string) => {
    setStatusFilter(status);
  };

  const filteredRequests = documentRequests.filter((doc) => {
    const matchesSearch =
      doc.code.toLowerCase().includes(searchTerm.toLowerCase()) ||
      doc.name.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesStatus =
      statusFilter === 'all' || doc.status === statusFilter;
    return matchesSearch && matchesStatus;
  });

  const statusCounts = {
    all: documentRequests.length,
    pending: documentRequests.filter((d) => d.status === 'pending').length,
    in_progress: documentRequests.filter((d) => d.status === 'in_progress').length,
    completed: documentRequests.filter((d) => d.status === 'completed').length,
    exception: documentRequests.filter((d) => d.status === 'exception').length,
    blocked: documentRequests.filter((d) => d.status === 'blocked').length,
  };

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Box sx={{ mb: 3 }}>
        <Typography variant="h4" sx={{ fontWeight: 600, mb: 2 }}>
          文档请求管理
        </Typography>
        <Typography variant="body2" color="text.secondary">
          创建和管理法务文档请求，协调业务背景与截止日期
        </Typography>
      </Box>

      <Card sx={{ mb: 3 }}>
        <CardContent>
          <Grid container spacing={2} alignItems="center">
            <Grid item xs={12} md={6}>
              <TextField
                fullWidth
                placeholder="搜索编号或名称..."
                value={searchTerm}
                onChange={handleSearch}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <SearchIcon />
                    </InputAdornment>
                  ),
                }}
              />
            </Grid>
            <Grid item xs={12} md={6} sx={{ display: 'flex', gap: 1, justifyContent: 'flex-end' }}>
              <Button variant="outlined" startIcon={<RefreshIcon />}>
                刷新
              </Button>
              <Button variant="contained" startIcon={<AddIcon />}>
                创建请求
              </Button>
            </Grid>
          </Grid>
        </CardContent>
      </Card>

      <Tabs
        value={tabValue}
        onChange={(_, v) => setTabValue(v)}
        sx={{ mb: 2 }}
      >
        <Tab
          label={
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              全部
              <Chip label={statusCounts.all} size="small" />
            </Box>
          }
          value="all"
        />
        <Tab
          label={
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              待处理
              <Chip label={statusCounts.pending} size="small" color="warning" />
            </Box>
          }
          value="pending"
        />
        <Tab
          label={
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              进行中
              <Chip label={statusCounts.in_progress} size="small" color="info" />
            </Box>
          }
          value="in_progress"
        />
        <Tab
          label={
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              已完成
              <Chip label={statusCounts.completed} size="small" color="success" />
            </Box>
          }
          value="completed"
        />
        <Tab
          label={
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              异常
              <Chip label={statusCounts.exception} size="small" color="error" />
            </Box>
          }
          value="exception"
        />
      </Tabs>

      <Grid container spacing={2}>
        {filteredRequests.map((doc) => (
          <Grid item xs={12} sm={6} md={4} key={doc.id}>
            <DocumentRequestCard data={doc} />
          </Grid>
        ))}
        {filteredRequests.length === 0 && (
          <Grid item xs={12}>
            <Box sx={{ textAlign: 'center', py: 8 }}>
              <Typography variant="h6" color="text.secondary">
                暂无数据
              </Typography>
              <Typography variant="body2" color="text.secondary">
                尝试调整筛选条件或创建新的文档请求
              </Typography>
            </Box>
          </Grid>
        )}
      </Grid>
    </Container>
  );
};
