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
  Alert,
} from '@mui/material';
import { useAppStore } from '../../stores';
import { statusColors, riskColors } from '../../styles';

export const ApiDebugPage: React.FC = () => {
  const { documentRequests, deadlines, materials } = useAppStore();

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Box sx={{ mb: 3 }}>
        <Typography variant="h4" sx={{ fontWeight: 600, mb: 2 }}>
          接口联调状态与Seed数据浏览
        </Typography>
        <Typography variant="body2" color="text.secondary">
          查看后端API联调状态，浏览已导入的Seed测试数据
        </Typography>
      </Box>

      <Alert severity="success" sx={{ mb: 3 }}>
        后端服务已启动: http://localhost:8000 | Swagger文档: http://localhost:8000/docs
      </Alert>

      <Grid container spacing={3}>
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 2 }}>
                <Typography variant="h6">文档请求</Typography>
                <Chip label={documentRequests.length} color="primary" />
              </Box>
              <TableContainer>
                <Table size="small">
                  <TableHead>
                    <TableRow>
                      <TableCell>编号</TableCell>
                      <TableCell>状态</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {documentRequests.slice(0, 5).map((doc) => (
                      <TableRow key={doc.id}>
                        <TableCell>{doc.code}</TableCell>
                        <TableCell>
                          <Chip
                            label={doc.status}
                            size="small"
                            sx={{
                              bgcolor: `${statusColors[doc.status]}20`,
                              color: statusColors[doc.status],
                              fontSize: '0.7rem',
                            }}
                          />
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </TableContainer>
              <Button fullWidth sx={{ mt: 2 }}>
                查看全部
              </Button>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 2 }}>
                <Typography variant="h6">截止日期</Typography>
                <Chip label={deadlines.length} color="primary" />
              </Box>
              <TableContainer>
                <Table size="small">
                  <TableHead>
                    <TableRow>
                      <TableCell>编号</TableCell>
                      <TableCell>状态</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {deadlines.slice(0, 5).map((dl) => (
                      <TableRow key={dl.id}>
                        <TableCell>{dl.code}</TableCell>
                        <TableCell>
                          <Chip
                            label={dl.status}
                            size="small"
                            sx={{
                              bgcolor: `${statusColors[dl.status]}20`,
                              color: statusColors[dl.status],
                              fontSize: '0.7rem',
                            }}
                          />
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </TableContainer>
              <Button fullWidth sx={{ mt: 2 }}>
                查看全部
              </Button>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 2 }}>
                <Typography variant="h6">材料清单</Typography>
                <Chip label={materials.length} color="primary" />
              </Box>
              <TableContainer>
                <Table size="small">
                  <TableHead>
                    <TableRow>
                      <TableCell>编号</TableCell>
                      <TableCell>状态</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {materials.slice(0, 5).map((mat) => (
                      <TableRow key={mat.id}>
                        <TableCell>{mat.code}</TableCell>
                        <TableCell>
                          <Chip
                            label={mat.status}
                            size="small"
                            sx={{
                              bgcolor: `${statusColors[mat.status]}20`,
                              color: statusColors[mat.status],
                              fontSize: '0.7rem',
                            }}
                          />
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </TableContainer>
              <Button fullWidth sx={{ mt: 2 }}>
                查看全部
              </Button>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Card sx={{ mt: 3 }}>
        <CardContent>
          <Typography variant="h6" sx={{ mb: 2 }}>
            API端点列表
          </Typography>
          <Grid container spacing={2}>
            {[
              { method: 'GET', path: '/document-requests/', desc: '获取文档请求列表' },
              { method: 'POST', path: '/document-requests/', desc: '创建文档请求' },
              { method: 'GET', path: '/deadlines/', desc: '获取截止日期列表' },
              { method: 'POST', path: '/deadlines/', desc: '创建截止日期' },
              { method: 'GET', path: '/material-lists/', desc: '获取材料清单列表' },
              { method: 'GET', path: '/calculate/completion-rate', desc: '获取准时完成率' },
              { method: 'GET', path: '/calculate/material-exception', desc: '检查材料异常' },
              { method: 'GET', path: '/calculate/summary', desc: '获取统计汇总' },
              { method: 'GET', path: '/audit-logs/', desc: '获取审计日志' },
            ].map((api, idx) => (
              <Grid item xs={12} sm={6} md={4} key={idx}>
                <Box sx={{ p: 1.5, bgcolor: 'background.default', borderRadius: 1 }}>
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 0.5 }}>
                    <Chip
                      label={api.method}
                      size="small"
                      color={api.method === 'GET' ? 'info' : 'success'}
                      sx={{ fontSize: '0.65rem', height: 20 }}
                    />
                    <Typography variant="body2" sx={{ fontFamily: 'monospace', fontSize: '0.8rem' }}>
                      {api.path}
                    </Typography>
                  </Box>
                  <Typography variant="caption" color="text.secondary">
                    {api.desc}
                  </Typography>
                </Box>
              </Grid>
            ))}
          </Grid>
        </CardContent>
      </Card>
    </Container>
  );
};
