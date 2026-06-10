import React from 'react';
import {
  Box,
  Container,
  Typography,
  Card,
  CardContent,
  Grid,
  Button,
  Chip,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
} from '@mui/material';
import { MaterialDataGrid } from '../../components';
import { useAppStore } from '../../stores';
import { statusColors } from '../../styles';

export const MaterialManagementPage: React.FC = () => {
  const { materials } = useAppStore();

  const pendingMaterials = materials.filter((m) => m.status === 'pending');
  const overdueMaterials = materials.filter((m) => {
    if (!m.deadline) return false;
    return new Date(m.deadline) < new Date();
  });

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Box sx={{ mb: 3 }}>
        <Typography variant="h4" sx={{ fontWeight: 600, mb: 2 }}>
          材料清单管理
        </Typography>
        <Typography variant="body2" color="text.secondary">
          管理材料清单，配置截止日期与金额数量关联
        </Typography>
      </Box>

      <Grid container spacing={2} sx={{ mb: 3 }}>
        <Grid item xs={6} sm={3}>
          <Card>
            <CardContent sx={{ textAlign: 'center' }}>
              <Typography variant="h4" sx={{ fontWeight: 700, color: 'primary.main' }}>
                {materials.length}
              </Typography>
              <Typography variant="caption" color="text.secondary">
                材料总数
              </Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Card>
            <CardContent sx={{ textAlign: 'center' }}>
              <Typography variant="h4" sx={{ fontWeight: 700, color: 'warning.main' }}>
                {pendingMaterials.length}
              </Typography>
              <Typography variant="caption" color="text.secondary">
                待处理
              </Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Card>
            <CardContent sx={{ textAlign: 'center' }}>
              <Typography variant="h4" sx={{ fontWeight: 700, color: 'error.main' }}>
                {overdueMaterials.length}
              </Typography>
              <Typography variant="caption" color="text.secondary">
                已逾期
              </Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Card>
            <CardContent sx={{ textAlign: 'center' }}>
              <Typography variant="h4" sx={{ fontWeight: 700, color: 'success.main' }}>
                {materials.length - pendingMaterials.length - overdueMaterials.length}
              </Typography>
              <Typography variant="caption" color="text.secondary">
                已完成
              </Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Card sx={{ mb: 3 }}>
        <CardContent>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 2 }}>
            <Typography variant="h6">材料清单</Typography>
            <Button variant="contained">添加材料</Button>
          </Box>
          <MaterialDataGrid rows={materials} />
        </CardContent>
      </Card>
    </Container>
  );
};
