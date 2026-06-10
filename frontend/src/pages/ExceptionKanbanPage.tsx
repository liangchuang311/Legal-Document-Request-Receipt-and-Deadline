import React from 'react';
import {
  Box,
  Container,
  Typography,
  Card,
  CardContent,
  Grid,
  Chip,
  Button,
  LinearProgress,
} from '@mui/material';
import {
  Warning as WarningIcon,
  CheckCircle as CheckIcon,
  Schedule as ScheduleIcon,
} from '@mui/icons-material';
import { useAppStore } from '../../stores';
import { ExceptionPanel } from '../../components';
import { statusColors } from '../../styles';

export const ExceptionKanbanPage: React.FC = () => {
  const { documentRequests, materials, currentException } = useAppStore();

  const blockedDocs = documentRequests.filter(
    (d) => d.status === 'blocked' || d.status === 'exception'
  );
  const overdueMaterials = materials.filter((m) => {
    if (!m.deadline) return false;
    return new Date(m.deadline) < new Date() && m.status === 'pending';
  });

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Box sx={{ mb: 3 }}>
        <Typography variant="h4" sx={{ fontWeight: 600, mb: 2 }}>
          异常处理看板
        </Typography>
        <Typography variant="body2" color="text.secondary">
          处理材料缺失、截止期冲突等异常情况，确保业务正常流转
        </Typography>
      </Box>

      {currentException && currentException.has_exception && (
        <ExceptionPanel
          exception={currentException}
          onProcess={() => console.log('处理异常')}
        />
      )}

      <Grid container spacing={3}>
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2 }}>
                <WarningIcon sx={{ color: 'error.main' }} />
                <Typography variant="h6">异常文档请求</Typography>
                <Chip label={blockedDocs.length} color="error" size="small" />
              </Box>
              {blockedDocs.length > 0 ? (
                blockedDocs.map((doc) => (
                  <Box
                    key={doc.id}
                    sx={{
                      p: 2,
                      mb: 1,
                      bgcolor: 'background.default',
                      borderRadius: 1,
                      borderLeft: `4px solid ${statusColors.exception}`,
                    }}
                  >
                    <Typography variant="subtitle2" sx={{ fontWeight: 600 }}>
                      {doc.code}
                    </Typography>
                    <Typography variant="body2" color="text.secondary">
                      {doc.name}
                    </Typography>
                    <Box sx={{ mt: 1 }}>
                      <Chip
                        label={doc.status}
                        size="small"
                        sx={{
                          bgcolor: `${statusColors.exception}20`,
                          color: statusColors.exception,
                        }}
                      />
                    </Box>
                  </Box>
                ))
              ) : (
                <Box sx={{ textAlign: 'center', py: 4 }}>
                  <CheckIcon sx={{ fontSize: 48, color: 'success.main', mb: 1 }} />
                  <Typography color="text.secondary">暂无异常文档请求</Typography>
                </Box>
              )}
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2 }}>
                <ScheduleIcon sx={{ color: 'warning.main' }} />
                <Typography variant="h6">逾期材料</Typography>
                <Chip label={overdueMaterials.length} color="warning" size="small" />
              </Box>
              {overdueMaterials.length > 0 ? (
                overdueMaterials.map((mat) => (
                  <Box
                    key={mat.id}
                    sx={{
                      p: 2,
                      mb: 1,
                      bgcolor: 'background.default',
                      borderRadius: 1,
                      borderLeft: `4px solid ${statusColors.pending}`,
                    }}
                  >
                    <Typography variant="subtitle2" sx={{ fontWeight: 600 }}>
                      {mat.code}
                    </Typography>
                    <Typography variant="body2" color="text.secondary">
                      {mat.name}
                    </Typography>
                    {mat.deadline && (
                      <Typography variant="caption" color="error">
                        逾期至: {new Date(mat.deadline).toLocaleDateString()}
                      </Typography>
                    )}
                  </Box>
                ))
              ) : (
                <Box sx={{ textAlign: 'center', py: 4 }}>
                  <CheckIcon sx={{ fontSize: 48, color: 'success.main', mb: 1 }} />
                  <Typography color="text.secondary">暂无逾期材料</Typography>
                </Box>
              )}
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12}>
          <Card>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 2 }}>
                异常处理指引
              </Typography>
              <Grid container spacing={2}>
                <Grid item xs={12} md={4}>
                  <Box sx={{ p: 2, bgcolor: 'background.default', borderRadius: 1 }}>
                    <Typography variant="subtitle2" sx={{ fontWeight: 600, mb: 1 }}>
                      1. 材料缺失
                    </Typography>
                    <Typography variant="body2" color="text.secondary">
                      联系责任人补交材料，更新截止日期，评估是否需要延期处理
                    </Typography>
                  </Box>
                </Grid>
                <Grid item xs={12} md={4}>
                  <Box sx={{ p: 2, bgcolor: 'background.default', borderRadius: 1 }}>
                    <Typography variant="subtitle2" sx={{ fontWeight: 600, mb: 1 }}>
                      2. 截止期冲突
                    </Typography>
                    <Typography variant="body2" color="text.secondary">
                      重新评估优先级，调整截止日期，必要时启动应急流程
                    </Typography>
                  </Box>
                </Grid>
                <Grid item xs={12} md={4}>
                  <Box sx={{ p: 2, bgcolor: 'background.default', borderRadius: 1 }}>
                    <Typography variant="subtitle2" sx={{ fontWeight: 600, mb: 1 }}>
                      3. 业务背景不清
                    </Typography>
                    <Typography variant="body2" color="text.secondary">
                      补充业务背景信息，关联法务意见，确保决策可解释
                    </Typography>
                  </Box>
                </Grid>
              </Grid>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Container>
  );
};
