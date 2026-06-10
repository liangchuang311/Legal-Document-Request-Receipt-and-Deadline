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
  List,
  ListItem,
  ListItemText,
  Divider,
} from '@mui/material';
import { format } from 'date-fns';
import { useAppStore } from '../../stores';
import { statusColors, riskColors } from '../../styles';
import { Deadline } from '../../types';

export const DeadlineManagementPage: React.FC = () => {
  const { deadlines } = useAppStore();

  const sortedDeadlines = [...deadlines].sort((a, b) => {
    if (!a.deadline_time) return 1;
    if (!b.deadline_time) return -1;
    return new Date(a.deadline_time).getTime() - new Date(b.deadline_time).getTime();
  });

  const upcomingDeadlines = sortedDeadlines.filter((d) => {
    if (!d.deadline_time) return false;
    return new Date(d.deadline_time) > new Date();
  });

  const overdueDeadlines = sortedDeadlines.filter((d) => {
    if (!d.deadline_time) return false;
    return new Date(d.deadline_time) < new Date();
  });

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Box sx={{ mb: 3 }}>
        <Typography variant="h4" sx={{ fontWeight: 600, mb: 2 }}>
          截止日期复核工作台
        </Typography>
        <Typography variant="body2" color="text.secondary">
          排布和复核截止日期，生成版本快照，保留变更记录
        </Typography>
      </Box>

      <Grid container spacing={3}>
        <Grid item xs={12} md={8}>
          <Card>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 2 }}>
                即将到期 ({upcomingDeadlines.length})
              </Typography>
              <List>
                {upcomingDeadlines.slice(0, 10).map((dl) => (
                  <React.Fragment key={dl.id}>
                    <ListItem
                      sx={{
                        bgcolor: 'background.default',
                        borderRadius: 1,
                        mb: 1,
                        borderLeft: `4px solid ${statusColors[dl.status] || '#9e9e9e'}`,
                      }}
                    >
                      <ListItemText
                        primary={
                          <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                            <Typography variant="subtitle2" sx={{ fontWeight: 600 }}>
                              {dl.code} - {dl.name}
                            </Typography>
                            <Chip
                              label={dl.status}
                              size="small"
                              sx={{
                                bgcolor: `${statusColors[dl.status] || '#9e9e9e'}20`,
                                color: statusColors[dl.status] || '#9e9e9e',
                              }}
                            />
                          </Box>
                        }
                        secondary={
                          <Box sx={{ mt: 0.5 }}>
                            <Typography variant="caption" color="text.secondary">
                              截止时间: {dl.deadline_time && format(new Date(dl.deadline_time), 'yyyy-MM-dd HH:mm')}
                            </Typography>
                            {dl.responsible_name && (
                              <Typography variant="caption" sx={{ display: 'block' }}>
                                负责人: {dl.responsible_name}
                              </Typography>
                            )}
                          </Box>
                        }
                      />
                    </ListItem>
                    <Divider />
                  </React.Fragment>
                ))}
              </List>
            </CardContent>
          </Card>

          <Card sx={{ mt: 3 }}>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 2, color: 'error.main' }}>
                已逾期 ({overdueDeadlines.length})
              </Typography>
              <List>
                {overdueDeadlines.map((dl) => (
                  <React.Fragment key={dl.id}>
                    <ListItem
                      sx={{
                        bgcolor: '#ffebee',
                        borderRadius: 1,
                        mb: 1,
                        borderLeft: `4px solid ${statusColors.exception}`,
                      }}
                    >
                      <ListItemText
                        primary={
                          <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                            <Typography variant="subtitle2" sx={{ fontWeight: 600 }}>
                              {dl.code} - {dl.name}
                            </Typography>
                            <Chip
                              label="已逾期"
                              size="small"
                              color="error"
                            />
                          </Box>
                        }
                        secondary={
                          <Box sx={{ mt: 0.5 }}>
                            <Typography variant="caption" color="error">
                              截止时间: {dl.deadline_time && format(new Date(dl.deadline_time), 'yyyy-MM-dd HH:mm')}
                            </Typography>
                            {dl.responsible_name && (
                              <Typography variant="caption" sx={{ display: 'block' }}>
                                负责人: {dl.responsible_name}
                              </Typography>
                            )}
                          </Box>
                        }
                      />
                    </ListItem>
                    <Divider />
                  </React.Fragment>
                ))}
              </List>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 2 }}>
                操作指引
              </Typography>
              <Box sx={{ p: 2, bgcolor: 'background.default', borderRadius: 1, mb: 2 }}>
                <Typography variant="subtitle2" sx={{ fontWeight: 600, mb: 1 }}>
                  调整截止日期
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  修改截止日期将自动生成版本快照，保留旧值、新值、原因和复核人
                </Typography>
              </Box>
              <Box sx={{ p: 2, bgcolor: 'background.default', borderRadius: 1, mb: 2 }}>
                <Typography variant="subtitle2" sx={{ fontWeight: 600, mb: 1 }}>
                  复核流程
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  所有截止日期变更需要经过复核人确认，确保变更合理且可追溯
                </Typography>
              </Box>
              <Button fullWidth variant="outlined">
                查看历史快照
              </Button>
            </CardContent>
          </Card>

          <Card sx={{ mt: 2 }}>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 2 }}>
                来源渠道统计
              </Typography>
              {['manual', 'api', 'batch', 'system_import'].map((channel) => {
                const count = deadlines.filter((d) => d.source_channel === channel).length;
                return (
                  <Box
                    key={channel}
                    sx={{
                      display: 'flex',
                      justifyContent: 'space-between',
                      alignItems: 'center',
                      py: 1,
                      borderBottom: '1px solid #eee',
                    }}
                  >
                    <Typography variant="body2">{channel}</Typography>
                    <Chip label={count} size="small" />
                  </Box>
                );
              })}
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Container>
  );
};
