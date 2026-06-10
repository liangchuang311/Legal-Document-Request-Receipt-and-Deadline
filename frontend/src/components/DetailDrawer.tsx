import React from 'react';
import {
  Drawer,
  Box,
  Typography,
  IconButton,
  Divider,
  Chip,
  Timeline,
  TimelineItem,
  TimelineSeparator,
  TimelineConnector,
  TimelineContent,
  TimelineDot,
} from '@mui/material';
import { Close as CloseIcon } from '@mui/icons-material';
import { format } from 'date-fns';
import {
  DocumentRequest,
  Deadline,
  MaterialList,
  TransferRecord,
  AuditLog,
} from '../../types';
import { statusColors, riskColors } from '../../styles';

interface Props {
  open: boolean;
  onClose: () => void;
  documentRequest?: DocumentRequest | null;
  deadlines?: Deadline[];
  materials?: MaterialList[];
  transferRecords?: TransferRecord[];
  auditLogs?: AuditLog[];
}

export const DetailDrawer: React.FC<Props> = ({
  open,
  onClose,
  documentRequest,
  deadlines = [],
  materials = [],
  transferRecords = [],
  auditLogs = [],
}) => {
  if (!documentRequest) return null;

  return (
    <Drawer anchor="right" open={open} onClose={onClose}>
      <Box sx={{ width: 500, p: 3 }}>
        <Box
          sx={{
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            mb: 2,
          }}
        >
          <Typography variant="h6" sx={{ fontWeight: 600 }}>
            业务背景详情
          </Typography>
          <IconButton onClick={onClose}>
            <CloseIcon />
          </IconButton>
        </Box>

        <Divider sx={{ mb: 2 }} />

        <Box sx={{ mb: 3 }}>
          <Typography variant="subtitle2" color="text.secondary">
            文档请求
          </Typography>
          <Typography variant="h6" sx={{ mt: 0.5 }}>
            {documentRequest.code} - {documentRequest.name}
          </Typography>
          <Box sx={{ display: 'flex', gap: 1, mt: 1, flexWrap: 'wrap' }}>
            <Chip
              label={documentRequest.status}
              size="small"
              sx={{
                bgcolor: `${statusColors[documentRequest.status]}20`,
                color: statusColors[documentRequest.status],
              }}
            />
            {documentRequest.responsible_name && (
              <Chip
                label={documentRequest.responsible_name}
                size="small"
                variant="outlined"
              />
            )}
            {documentRequest.impact_scope && (
              <Chip
                label={documentRequest.impact_scope}
                size="small"
                variant="outlined"
              />
            )}
          </Box>
          {documentRequest.deadline && (
            <Typography variant="body2" sx={{ mt: 1, color: 'text.secondary' }}>
              截止时间: {format(new Date(documentRequest.deadline), 'yyyy-MM-dd HH:mm')}
            </Typography>
          )}
          {documentRequest.description && (
            <Typography variant="body2" sx={{ mt: 1 }}>
              {documentRequest.description}
            </Typography>
          )}
        </Box>

        {deadlines.length > 0 && (
          <Box sx={{ mb: 3 }}>
            <Typography variant="subtitle2" color="text.secondary">
              关联截止日期
            </Typography>
            {deadlines.map((dl) => (
              <Box
                key={dl.id}
                sx={{
                  bgcolor: 'background.default',
                  borderRadius: 1,
                  p: 1.5,
                  mt: 1,
                }}
              >
                <Typography variant="body2" sx={{ fontWeight: 500 }}>
                  {dl.code} - {dl.name}
                </Typography>
                <Typography variant="caption" color="text.secondary">
                  {dl.deadline_time &&
                    format(new Date(dl.deadline_time), 'yyyy-MM-dd HH:mm')}
                </Typography>
              </Box>
            ))}
          </Box>
        )}

        {materials.length > 0 && (
          <Box sx={{ mb: 3 }}>
            <Typography variant="subtitle2" color="text.secondary">
              材料清单
            </Typography>
            {materials.map((mat) => (
              <Box
                key={mat.id}
                sx={{
                  bgcolor: 'background.default',
                  borderRadius: 1,
                  p: 1.5,
                  mt: 1,
                }}
              >
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" sx={{ fontWeight: 500 }}>
                    {mat.code} - {mat.name}
                  </Typography>
                  <Chip
                    label={mat.status}
                    size="small"
                    sx={{
                      bgcolor: `${statusColors[mat.status]}20`,
                      color: statusColors[mat.status],
                      fontSize: '0.7rem',
                    }}
                  />
                </Box>
                {mat.amount && (
                  <Typography variant="caption" color="text.secondary">
                    金额: ¥{mat.amount.toLocaleString()}
                  </Typography>
                )}
              </Box>
            ))}
          </Box>
        )}

        {transferRecords.length > 0 && (
          <Box sx={{ mb: 3 }}>
            <Typography variant="subtitle2" color="text.secondary">
              历史时间线
            </Typography>
            <Timeline sx={{ p: 0, mt: 1 }}>
              {transferRecords.map((record) => (
                <TimelineItem key={record.id}>
                  <TimelineSeparator>
                    <TimelineDot
                      sx={{
                        bgcolor: statusColors[record.status] || '#9e9e9e',
                      }}
                    />
                    <TimelineConnector />
                  </TimelineSeparator>
                  <TimelineContent>
                    <Typography variant="body2" sx={{ fontWeight: 500 }}>
                      {record.name}
                    </Typography>
                    <Typography variant="caption" color="text.secondary">
                      {record.responsible_name} |{' '}
                      {format(new Date(record.created_at), 'yyyy-MM-dd HH:mm')}
                    </Typography>
                    {record.conclusion && (
                      <Typography variant="caption" sx={{ display: 'block', mt: 0.5 }}>
                        {record.conclusion}
                      </Typography>
                    )}
                  </TimelineContent>
                </TimelineItem>
              ))}
            </Timeline>
          </Box>
        )}

        {auditLogs.length > 0 && (
          <Box>
            <Typography variant="subtitle2" color="text.secondary">
              审计日志
            </Typography>
            {auditLogs.map((log) => (
              <Box
                key={log.id}
                sx={{
                  bgcolor: 'background.default',
                  borderRadius: 1,
                  p: 1.5,
                  mt: 1,
                }}
              >
                <Typography variant="caption">
                  {log.action} - {log.entity_type}
                </Typography>
                <Typography variant="caption" color="text.secondary" sx={{ display: 'block' }}>
                  {log.operator_name || 'System'} |{' '}
                  {format(new Date(log.created_at), 'yyyy-MM-dd HH:mm')}
                </Typography>
              </Box>
            ))}
          </Box>
        )}
      </Box>
    </Drawer>
  );
};
