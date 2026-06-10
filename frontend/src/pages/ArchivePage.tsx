import React from 'react';
import {
  Box,
  Container,
  Typography,
  Card,
  CardContent,
  Grid,
  Button,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Chip,
} from '@mui/material';
import { format } from 'date-fns';
import { useAppStore } from '../../stores';
import { statusColors } from '../../styles';

export const ArchivePage: React.FC = () => {
  const { documentRequests, transferRecords } = useAppStore();

  const completedDocs = documentRequests.filter(
    (d) => d.status === 'completed' || d.status === 'archived'
  );

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Box sx={{ mb: 3 }}>
        <Typography variant="h4" sx={{ fontWeight: 600, mb: 2 }}>
          结果归档
        </Typography>
        <Typography variant="body2" color="text.secondary">
          归档法务意见和处理结论，生成证据链接
        </Typography>
      </Box>

      <Card>
        <CardContent>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 2 }}>
            <Typography variant="h6">可归档文档请求</Typography>
            <Button variant="contained" disabled={completedDocs.length === 0}>
              批量归档
            </Button>
          </Box>

          <TableContainer>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell>编号</TableCell>
                  <TableCell>名称</TableCell>
                  <TableCell>状态</TableCell>
                  <TableCell>负责人</TableCell>
                  <TableCell>截止时间</TableCell>
                  <TableCell>操作</TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {completedDocs.map((doc) => (
                  <TableRow key={doc.id}>
                    <TableCell>
                      <Typography variant="body2" sx={{ fontWeight: 500 }}>
                        {doc.code}
                      </Typography>
                    </TableCell>
                    <TableCell>{doc.name}</TableCell>
                    <TableCell>
                      <Chip
                        label={doc.status}
                        size="small"
                        sx={{
                          bgcolor: `${statusColors[doc.status] || '#9e9e9e'}20`,
                          color: statusColors[doc.status] || '#9e9e9e',
                        }}
                      />
                    </TableCell>
                    <TableCell>{doc.responsible_name || '-'}</TableCell>
                    <TableCell>
                      {doc.deadline
                        ? format(new Date(doc.deadline), 'yyyy-MM-dd')
                        : '-'}
                    </TableCell>
                    <TableCell>
                      <Button size="small" variant="outlined">
                        归档
                      </Button>
                    </TableCell>
                  </TableRow>
                ))}
                {completedDocs.length === 0 && (
                  <TableRow>
                    <TableCell colSpan={6} sx={{ textAlign: 'center', py: 4 }}>
                      <Typography color="text.secondary">
                        暂无已完成的项目可归档
                      </Typography>
                    </TableCell>
                  </TableRow>
                )}
              </TableBody>
            </Table>
          </TableContainer>
        </CardContent>
      </Card>

      <Card sx={{ mt: 3 }}>
        <CardContent>
          <Typography variant="h6" sx={{ mb: 2 }}>
            归档注意事项
          </Typography>
          <Grid container spacing={2}>
            <Grid item xs={12} md={4}>
              <Box sx={{ p: 2, bgcolor: 'background.default', borderRadius: 1 }}>
                <Typography variant="subtitle2" sx={{ fontWeight: 600, mb: 1 }}>
                  异常阻止归档
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  当出现材料缺失或截止期冲突时，系统必须阻止进入最终归档
                </Typography>
              </Box>
            </Grid>
            <Grid item xs={12} md={4}>
              <Box sx={{ p: 2, bgcolor: 'background.default', borderRadius: 1 }}>
                <Typography variant="subtitle2" sx={{ fontWeight: 600, mb: 1 }}>
                  生成证据链接
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  归档时自动生成证据链接别名，便于追溯和审计
                </Typography>
              </Box>
            </Grid>
            <Grid item xs={12} md={4}>
              <Box sx={{ p: 2, bgcolor: 'background.default', borderRadius: 1 }}>
                <Typography variant="subtitle2" sx={{ fontWeight: 600, mb: 1 }}>
                  完整历史记录
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  保留完整的流转记录和复核意见，确保结果可解释
                </Typography>
              </Box>
            </Grid>
          </Grid>
        </CardContent>
      </Card>
    </Container>
  );
};
