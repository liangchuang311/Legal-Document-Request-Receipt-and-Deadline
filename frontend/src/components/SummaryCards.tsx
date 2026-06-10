import React from 'react';
import { Box, Card, CardContent, Typography, Grid, Chip } from '@mui/material';
import { SummaryReportResponse } from '../../types';
import { statusColors } from '../../styles';

interface Props {
  data: SummaryReportResponse;
}

export const SummaryCards: React.FC<Props> = ({ data }) => {
  return (
    <Grid container spacing={2}>
      <Grid item xs={6} sm={4} md={2}>
        <Card>
          <CardContent sx={{ textAlign: 'center' }}>
            <Typography variant="h4" sx={{ fontWeight: 700, color: 'primary.main' }}>
              {data.total_document_requests}
            </Typography>
            <Typography variant="caption" color="text.secondary">
              总请求数
            </Typography>
          </CardContent>
        </Card>
      </Grid>

      <Grid item xs={6} sm={4} md={2}>
        <Card>
          <CardContent sx={{ textAlign: 'center' }}>
            <Typography
              variant="h4"
              sx={{ fontWeight: 700, color: statusColors.pending }}
            >
              {data.pending_requests}
            </Typography>
            <Typography variant="caption" color="text.secondary">
              待处理
            </Typography>
          </CardContent>
        </Card>
      </Grid>

      <Grid item xs={6} sm={4} md={2}>
        <Card>
          <CardContent sx={{ textAlign: 'center' }}>
            <Typography
              variant="h4"
              sx={{ fontWeight: 700, color: statusColors.completed }}
            >
              {data.completed_requests}
            </Typography>
            <Typography variant="caption" color="text.secondary">
              已完成
            </Typography>
          </CardContent>
        </Card>
      </Grid>

      <Grid item xs={6} sm={4} md={2}>
        <Card>
          <CardContent sx={{ textAlign: 'center' }}>
            <Typography
              variant="h4"
              sx={{ fontWeight: 700, color: statusColors.exception }}
            >
              {data.exception_count}
            </Typography>
            <Typography variant="caption" color="text.secondary">
              异常数
            </Typography>
          </CardContent>
        </Card>
      </Grid>

      <Grid item xs={6} sm={4} md={2}>
        <Card>
          <CardContent sx={{ textAlign: 'center' }}>
            <Typography
              variant="h4"
              sx={{ fontWeight: 700, color: statusColors.in_progress }}
            >
              {data.completion_rate.toFixed(1)}%
            </Typography>
            <Typography variant="caption" color="text.secondary">
              完成率
            </Typography>
          </CardContent>
        </Card>
      </Grid>

      <Grid item xs={6} sm={4} md={2}>
        <Card>
          <CardContent sx={{ textAlign: 'center' }}>
            <Typography variant="h4" sx={{ fontWeight: 700 }}>
              {data.average_completion_time.toFixed(1)}
            </Typography>
            <Typography variant="caption" color="text.secondary">
              平均完成时间
            </Typography>
          </CardContent>
        </Card>
      </Grid>
    </Grid>
  );
};
