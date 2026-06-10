import React from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  LinearProgress,
  Chip,
} from '@mui/material';
import { CompletionRateResponse } from '../../types';
import { statusColors } from '../../styles';

interface Props {
  data: CompletionRateResponse;
}

export const CompletionRateDashboard: React.FC<Props> = ({ data }) => {
  return (
    <Box sx={{ p: 2 }}>
      <Typography variant="h6" sx={{ mb: 3, fontWeight: 600 }}>
        准时完成率驾驶舱
      </Typography>

      <Grid container spacing={2}>
        <Grid item xs={12} md={3}>
          <Card sx={{ height: '100%' }}>
            <CardContent>
              <Box className="gauge-container">
                <Box
                  className="gauge-value"
                  sx={{ color: getGaugeColor(data.overall_rate) }}
                >
                  {data.overall_rate}%
                </Box>
                <Typography className="gauge-label">总体完成率</Typography>
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={9}>
          <Grid container spacing={2}>
            <Grid item xs={12} sm={6} md={4}>
              <StatCard
                title="文档请求得分"
                value={`${data.document_request_score}%`}
                progress={data.document_request_score}
                color={statusColors.in_progress}
              />
            </Grid>
            <Grid item xs={12} sm={6} md={4}>
              <StatCard
                title="截止日期覆盖"
                value={`${data.deadline_coverage_score}%`}
                progress={data.deadline_coverage_score}
                color={statusColors.pending}
              />
            </Grid>
            <Grid item xs={12} sm={6} md={4}>
              <StatCard
                title="材料完成度"
                value={`${data.material_completion_score}%`}
                progress={data.material_completion_score}
                color={statusColors.completed}
              />
            </Grid>
          </Grid>
        </Grid>

        <Grid item xs={12}>
          <Card>
            <CardContent>
              <Typography variant="subtitle2" sx={{ mb: 2 }}>
                异常统计
              </Typography>
              <Chip
                label={`异常次数: ${data.exception_count}`}
                sx={{
                  bgcolor: data.exception_count > 0 ? '#ffebee' : '#e8f5e9',
                  color: data.exception_count > 0 ? '#c62828' : '#2e7d32',
                  fontWeight: 600,
                }}
              />
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12}>
          <Card>
            <CardContent>
              <Typography variant="subtitle2" sx={{ mb: 2 }}>
                详细分解
              </Typography>
              <Grid container spacing={2}>
                <Grid item xs={6} sm={4} md={3}>
                  <Typography variant="caption" color="text.secondary">
                    总文档数
                  </Typography>
                  <Typography variant="h6">
                    {data.breakdown.total_documents}
                  </Typography>
                </Grid>
                <Grid item xs={6} sm={4} md={3}>
                  <Typography variant="caption" color="text.secondary">
                    已完成
                  </Typography>
                  <Typography variant="h6" sx={{ color: statusColors.completed }}>
                    {data.breakdown.completed_documents}
                  </Typography>
                </Grid>
                <Grid item xs={6} sm={4} md={3}>
                  <Typography variant="caption" color="text.secondary">
                    待处理
                  </Typography>
                  <Typography variant="h6" sx={{ color: statusColors.pending }}>
                    {data.breakdown.pending_documents}
                  </Typography>
                </Grid>
                <Grid item xs={6} sm={4} md={3}>
                  <Typography variant="caption" color="text.secondary">
                    已阻塞
                  </Typography>
                  <Typography variant="h6" sx={{ color: statusColors.blocked }}>
                    {data.breakdown.blocked_documents}
                  </Typography>
                </Grid>
              </Grid>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
};

interface StatCardProps {
  title: string;
  value: string;
  progress: number;
  color: string;
}

const StatCard: React.FC<StatCardProps> = ({ title, value, progress, color }) => (
  <Card sx={{ height: '100%' }}>
    <CardContent>
      <Typography variant="caption" color="text.secondary">
        {title}
      </Typography>
      <Typography variant="h5" sx={{ fontWeight: 600, mb: 1 }}>
        {value}
      </Typography>
      <LinearProgress
        variant="determinate"
        value={progress}
        sx={{
          height: 6,
          borderRadius: 3,
          bgcolor: '#e0e0e0',
          '& .MuiLinearProgress-bar': {
            bgcolor: color,
            borderRadius: 3,
          },
        }}
      />
    </CardContent>
  </Card>
);

function getGaugeColor(value: number): string {
  if (value >= 80) return '#4caf50';
  if (value >= 60) return '#ff9800';
  return '#f44336';
}
